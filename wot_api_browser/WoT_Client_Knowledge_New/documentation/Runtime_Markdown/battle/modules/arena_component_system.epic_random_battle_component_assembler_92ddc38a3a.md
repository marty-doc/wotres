# arena_component_system.epic_random_battle_component_assembler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/arena_component_system.epic_random_battle_component_assembler
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:25

## Objects

### arena_component_system.epic_random_battle_component_assembler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/arena_component_system/epic_random_battle_component_assembler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ClientArenaComponentAssembler", 
    "EpicRandomBattleComponentAssembler", 
    "absolute_import", 
    "getPlayerTypeSpecificComponentsForEpicRandom"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_addArenaComponent", 
    "_addArenaComponents", 
    "_assembleBonusCapsComponents", 
    "assembleComponents", 
    "disassembleComponents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler._addArenaComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentSystem, name, componentClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler._addArenaComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentSystem, componentsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler._assembleBonusCapsComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentSystem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler.assembleComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentSystem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler.disassembleComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentSystem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "assembleComponents", 
    "disassembleComponents"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler.assembleComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentSystem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler.disassembleComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentSystem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.epic_random_battle_component_assembler.getPlayerTypeSpecificComponentsForEpicRandom

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler - **DECLARES_METHOD** -> arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler.disassembleComponents (Runtime class dictionary)
- arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler - **DECLARES_METHOD** -> arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler._addArenaComponent (Runtime class dictionary)
- arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler - **DECLARES_METHOD** -> arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler._assembleBonusCapsComponents (Runtime class dictionary)
- arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler - **DECLARES_METHOD** -> arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler._addArenaComponents (Runtime class dictionary)
- arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler - **DECLARES_METHOD** -> arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler.assembleComponents (Runtime class dictionary)
- arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler - **INHERITS** -> arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler (Runtime class __bases__)
- arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler - **DECLARES_METHOD** -> arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler.disassembleComponents (Runtime class dictionary)
- arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler - **DECLARES_METHOD** -> arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler.assembleComponents (Runtime class dictionary)