# gui.battle_results.emblems

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.emblems
- **Objects:** 10
- **Updated:** 2026-12-02 11:04:31

## Objects

### gui.battle_results.emblems

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/emblems.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ClanEmblemFetcher", 
    "EMBLEM_TYPE", 
    "EmblemFetcher", 
    "adisp_process", 
    "createFetcher", 
    "g_clanCache"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.emblems.ClanEmblemFetcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fetch"
  ], 
  "bases": [
    "gui.battle_results.emblems.EmblemFetcher"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_results.emblems.ClanEmblemFetcher.fetch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.emblems.ClanEmblemFetcher"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_results.emblems.EMBLEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CLAN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.emblems.EmblemFetcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_formationDBID", 
    "_url", 
    "fetch", 
    "getURL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.emblems.EmblemFetcher.fetch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.emblems.EmblemFetcher"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.emblems.EmblemFetcher.getURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.emblems.EmblemFetcher"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.emblems.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_results.emblems.createFetcher

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.emblems.g_clanCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.emblems - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.battle_results.emblems.EmblemFetcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.emblems.EmblemFetcher - **DECLARES_METHOD** -> gui.battle_results.emblems.EmblemFetcher.getURL (Runtime class dictionary)
- gui.battle_results.emblems.EmblemFetcher - **DECLARES_METHOD** -> gui.battle_results.emblems.EmblemFetcher.fetch (Runtime class dictionary)
- gui.battle_results.emblems.ClanEmblemFetcher - **INHERITS** -> gui.battle_results.emblems.EmblemFetcher (Runtime class __bases__)
- gui.battle_results.emblems.ClanEmblemFetcher - **DECLARES_METHOD** -> gui.battle_results.emblems.ClanEmblemFetcher.fetch (Runtime class dictionary)
- gui.battle_results.emblems.EMBLEM_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)