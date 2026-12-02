# BattleRoyaleObserverInfoComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/BattleRoyaleObserverInfoComponent
- **Objects:** 4
- **Updated:** 2026-12-02 10:56:44

## Objects

### BattleRoyaleObserverInfoComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/BattleRoyaleObserverInfoComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BattleRoyaleObserverInfoComponent", 
    "BigWorld", 
    "Event", 
    "absolute_import"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### BattleRoyaleObserverInfoComponent.BattleRoyaleObserverInfoComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onTeamsMayRespawnChanged", 
    "set_teamsMayRespawn"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### BattleRoyaleObserverInfoComponent.BattleRoyaleObserverInfoComponent.onTeamsMayRespawnChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleRoyaleObserverInfoComponent.BattleRoyaleObserverInfoComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### BattleRoyaleObserverInfoComponent.BattleRoyaleObserverInfoComponent.set_teamsMayRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleRoyaleObserverInfoComponent.BattleRoyaleObserverInfoComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

## Relationships

- BattleRoyaleObserverInfoComponent.BattleRoyaleObserverInfoComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- BattleRoyaleObserverInfoComponent.BattleRoyaleObserverInfoComponent - **DECLARES_METHOD** -> BattleRoyaleObserverInfoComponent.BattleRoyaleObserverInfoComponent.set_teamsMayRespawn (Runtime class dictionary)
- BattleRoyaleObserverInfoComponent.BattleRoyaleObserverInfoComponent - **DECLARES_METHOD** -> BattleRoyaleObserverInfoComponent.BattleRoyaleObserverInfoComponent.onTeamsMayRespawnChanged (Runtime class dictionary)
- BattleRoyaleObserverInfoComponent - **IMPORTS** -> Event (Runtime module namespace reference)
- BattleRoyaleObserverInfoComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)