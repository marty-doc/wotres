# gui.clans.cache_providers.example_responses.clan_supply

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.clans.cache_providers.example_responses.clan_supply
- **Objects:** 2
- **Updated:** 2026-12-02 11:04:46

## Objects

### gui.clans.cache_providers.example_responses.clan_supply

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/clans/cache_providers/example_responses/clan_supply.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DataNames", 
    "EXAMPLE_DATA", 
    "time_utils"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.cache_providers.example_responses.clan_supply.DataNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "PROGRESSION_PROGRESS", 
    "PROGRESSION_SETTINGS", 
    "QUESTS_INFO", 
    "QUESTS_INFO_POST"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- gui.clans.cache_providers.example_responses.clan_supply.DataNames - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.cache_providers.example_responses.clan_supply - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)