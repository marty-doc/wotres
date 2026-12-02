# web.web_client_api.ui.strongholds

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/web.web_client_api.ui.strongholds
- **Objects:** 10
- **Updated:** 2026-12-02 11:23:48

## Objects

### web.web_client_api.ui.strongholds

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ui/strongholds.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ClanSupplyLogKeys", 
    "StrongholdsWebApiMixin", 
    "W2CSchema", 
    "absolute_import", 
    "getStrongholdUrl", 
    "shared_events", 
    "showClanSupplyView", 
    "w2c"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.ui.strongholds.ClanSupplyLogKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BACK_BUTTON", 
    "CLAN_LANDING", 
    "HANGAR_HEADER", 
    "NOTIFICATION", 
    "PROGRESSION_SCREEN", 
    "QUESTS_SCREEN", 
    "SIDEBAR_PROGRESSION", 
    "SIDEBAR_QUEST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.ui.strongholds.ClanSupplyLogKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.strongholds.ClanSupplyLogKeys"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.ui.strongholds.StrongholdsWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "openClanSupply", 
    "openStrongholds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.ui.strongholds.StrongholdsWebApiMixin.openClanSupply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.strongholds.StrongholdsWebApiMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.ui.strongholds.StrongholdsWebApiMixin.openStrongholds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.strongholds.StrongholdsWebApiMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.ui.strongholds.W2CSchema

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

### web.web_client_api.ui.strongholds.getStrongholdUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (urlName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.ui.strongholds.showClanSupplyView

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.ui.strongholds.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- web.web_client_api.ui.strongholds.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.strongholds.StrongholdsWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.strongholds.StrongholdsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.strongholds.StrongholdsWebApiMixin.openStrongholds (Runtime class dictionary)
- web.web_client_api.ui.strongholds.StrongholdsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.strongholds.StrongholdsWebApiMixin.openClanSupply (Runtime class dictionary)
- web.web_client_api.ui.strongholds - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- web.web_client_api.ui.strongholds.ClanSupplyLogKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- web.web_client_api.ui.strongholds.ClanSupplyLogKeys - **DECLARES_METHOD** -> web.web_client_api.ui.strongholds.ClanSupplyLogKeys._member_type_ (Runtime class dictionary)