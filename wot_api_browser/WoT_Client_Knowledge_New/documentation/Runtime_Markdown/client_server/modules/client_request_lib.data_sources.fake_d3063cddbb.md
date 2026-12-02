# client_request_lib.data_sources.fake

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/client_request_lib.data_sources.fake
- **Objects:** 105
- **Updated:** 2026-12-02 10:57:58

## Objects

### client_request_lib.data_sources.fake

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/client_request_lib/data_sources/fake.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "EXAMPLES", 
    "FakeDataAccessor", 
    "_doResponse", 
    "absolute_import", 
    "base", 
    "datetime", 
    "dt_time", 
    "exceptions", 
    "fake_method", 
    "get_gift_system_state", 
    "get_uilogging_session", 
    "paginated_method", 
    "post_gift_system_gift", 
    "random", 
    "string", 
    "time", 
    "time_utils", 
    "timedelta", 
    "viewitems", 
    "wraps"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor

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

### client_request_lib.data_sources.fake.FakeDataAccessor._compare_keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, example, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor._filter_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, fields)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor._request_data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.accept_application

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.accept_invite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.fake.FakeDataAccessor.account_statistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.assign_player

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.bulk_decline_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.fake.FakeDataAccessor.clan_statistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.create_applications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.create_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.fake.FakeDataAccessor.decline_application

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.decline_invite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.fake.FakeDataAccessor.get_account_applications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_account_applications_count_since

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_account_attribute_by_prefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### client_request_lib.data_sources.fake.FakeDataAccessor.get_account_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.fake.FakeDataAccessor.get_accounts_clans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_accounts_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_accounts_names

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_alive_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_applications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_favorite_attributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_globalmap_stats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_invites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_invites_count_since

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_members

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_provinces

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clans_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clans_ratings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_events_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_fronts_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_gift_system_state

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### client_request_lib.data_sources.fake.FakeDataAccessor.get_hangar_flag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_inventory_entitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_inventory_entitlements_v5

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_mapbox_progression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### client_request_lib.data_sources.fake.FakeDataAccessor.get_recommended_clans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_stronghold_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_strongholds_state

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_strongholds_statistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_teaser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_uilogging_session

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_unread_count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_wgsh_account_unit_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_wgsh_common_unit_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.get_wgsh_unit_info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.give_equipment_commander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.give_leadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.invite_players

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### client_request_lib.data_sources.fake.FakeDataAccessor.join_room

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.kick_player

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.leave_room

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.lock_reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, account_id, spa_token, jwt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.logout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.post_gift_system_gift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### client_request_lib.data_sources.fake.FakeDataAccessor.search_clans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.send_teaser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.set_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, entity_id, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.set_open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.set_readiness

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.set_vehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### client_request_lib.data_sources.fake.FakeDataAccessor.take_away_leadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.unassign_player

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.unlock_reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.FakeDataAccessor.user_season_statistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake._doResponse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, result, status_code, response_code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### client_request_lib.data_sources.fake.datetime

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

### client_request_lib.data_sources.fake.datetime.astimezone

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tz -> convert to local time in new timezone tz

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Missions and Objectives

### client_request_lib.data_sources.fake.datetime.combine

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

date, time -> datetime with same date and time fields

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.datetime.ctime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return ctime() style string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.datetime.date

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return date object with same year, month and day.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.datetime.dst

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.dst(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.datetime.fromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp[, tz] -> tz's local time from POSIX timestamp.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.datetime.isoformat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[sep] -> string in ISO 8601 format, YYYY-MM-DDTHH:MM:SS[.mmmmmm][+HH:MM].

sep is used to separate the year from the time, and defaults to 'T'.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.datetime.now

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[tz] -> new datetime with tz's local day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.datetime.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return datetime with new specified fields.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.datetime.strptime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

string, format -> new datetime parsed from a string (like time.strptime()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.datetime.time

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time but with tzinfo=None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.datetime.timetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.datetime.timetz

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time and tzinfo.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.datetime.tzname

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.tzname(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.datetime.utcfromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp -> UTC datetime from a POSIX timestamp (like time.time()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.datetime.utcnow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return a new datetime representing UTC day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.datetime.utcoffset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.utcoffset(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.datetime.utctimetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return UTC time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.dt_time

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

### client_request_lib.data_sources.fake.dt_time.dst

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.dst(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.dt_time"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.dt_time.isoformat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return string in ISO 8601 format, HH:MM:SS[.mmmmmm][+HH:MM].

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.dt_time"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.dt_time.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time with new specified fields.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.dt_time"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.dt_time.strftime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

format -> strftime() style string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.dt_time"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.dt_time.tzname

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.tzname(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.dt_time"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.dt_time.utcoffset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.utcoffset(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.dt_time"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.fake_method

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (example)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.get_gift_system_state

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (req_event_ids)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### client_request_lib.data_sources.fake.get_uilogging_session

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*_, **__)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Missions and Objectives

### client_request_lib.data_sources.fake.paginated_method

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.post_gift_system_gift

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### client_request_lib.data_sources.fake.timedelta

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

### client_request_lib.data_sources.fake.timedelta.total_seconds

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Total seconds in the duration.

**Attributes and Metadata (JSON):**

{
  "owner_class": "client_request_lib.data_sources.fake.timedelta"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### client_request_lib.data_sources.fake.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### client_request_lib.data_sources.fake.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

## Relationships

- client_request_lib.data_sources.fake - **IMPORTS** -> string (Runtime module namespace reference)
- client_request_lib.data_sources.fake.timedelta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- client_request_lib.data_sources.fake.timedelta - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.timedelta.total_seconds (Runtime class dictionary)
- client_request_lib.data_sources.fake - **IMPORTS** -> random (Runtime module namespace reference)
- client_request_lib.data_sources.fake - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- client_request_lib.data_sources.fake - **IMPORTS** -> client_request_lib.data_sources.base (Runtime module namespace reference)
- client_request_lib.data_sources.fake.datetime - **INHERITS** -> datetime.date (Runtime class __bases__)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.isoformat (Runtime class dictionary)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.ctime (Runtime class dictionary)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.replace (Runtime class dictionary)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.utctimetuple (Runtime class dictionary)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.utcoffset (Runtime class dictionary)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.utcnow (Runtime class dictionary)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.date (Runtime class dictionary)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.now (Runtime class dictionary)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.dst (Runtime class dictionary)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.astimezone (Runtime class dictionary)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.strptime (Runtime class dictionary)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.fromtimestamp (Runtime class dictionary)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.utcfromtimestamp (Runtime class dictionary)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.combine (Runtime class dictionary)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.timetuple (Runtime class dictionary)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.time (Runtime class dictionary)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.timetz (Runtime class dictionary)
- client_request_lib.data_sources.fake.datetime - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.datetime.tzname (Runtime class dictionary)
- client_request_lib.data_sources.fake.dt_time - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- client_request_lib.data_sources.fake.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.dt_time.isoformat (Runtime class dictionary)
- client_request_lib.data_sources.fake.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.dt_time.replace (Runtime class dictionary)
- client_request_lib.data_sources.fake.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.dt_time.dst (Runtime class dictionary)
- client_request_lib.data_sources.fake.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.dt_time.utcoffset (Runtime class dictionary)
- client_request_lib.data_sources.fake.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.dt_time.strftime (Runtime class dictionary)
- client_request_lib.data_sources.fake.dt_time - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.dt_time.tzname (Runtime class dictionary)
- client_request_lib.data_sources.fake - **IMPORTS** -> time (Runtime module namespace reference)
- client_request_lib.data_sources.fake - **IMPORTS** -> client_request_lib.exceptions (Runtime module namespace reference)
- client_request_lib.data_sources.fake.FakeDataAccessor - **INHERITS** -> client_request_lib.data_sources.base.BaseDataAccessor (Runtime class __bases__)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.user_season_statistics (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_stronghold_info (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.lock_reserve (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.kick_player (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_wgsh_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_clans_info (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.clan_statistics (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor._compare_keys (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.post_gift_system_gift (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.decline_invite (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.give_equipment_commander (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.leave_room (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_recommended_clans (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_account_applications_count_since (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.bulk_decline_invites (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor._request_data (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_inventory_entitlements (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.unlock_reserve (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_invites (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.create_applications (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.accept_invite (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_favorite_attributes (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.take_away_leadership (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_gift_system_state (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_hangar_flag (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.join_room (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_events_data (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_clans_ratings (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_alive_status (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_accounts_clans (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_wgsh_common_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.search_clans (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.set_readiness (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_account_applications (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_unread_count (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_invites_count_since (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_uilogging_session (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.account_statistics (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_account_invites (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.give_leadership (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.unassign_player (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_wgsh_account_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.set_vehicle (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_globalmap_stats (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.assign_player (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.create_invites (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_provinces (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_accounts_names (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.set_open (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor._filter_data (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.invite_players (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.set_data (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_mapbox_progression (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_teaser (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.accept_application (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_account_attribute_by_prefix (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_fronts_info (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.send_teaser (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_accounts_info (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_strongholds_statistics (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_inventory_entitlements_v5 (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_strongholds_state (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_applications (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.decline_application (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_members (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.logout (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor - **DECLARES_METHOD** -> client_request_lib.data_sources.fake.FakeDataAccessor.login (Runtime class dictionary)