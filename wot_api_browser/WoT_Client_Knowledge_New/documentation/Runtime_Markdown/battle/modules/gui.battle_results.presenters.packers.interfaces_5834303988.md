# gui.battle_results.presenters.packers.interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.presenters.packers.interfaces
- **Objects:** 10
- **Updated:** 2026-12-02 11:04:35

## Objects

### gui.battle_results.presenters.packers.interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/presenters/packers/interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "IBattleResultsPacker", 
    "ICurrencyPacker", 
    "IStatisticsPacker", 
    "ITooltipPacker", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker.updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.interfaces.ICurrencyPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.interfaces.ICurrencyPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.interfaces.ICurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.interfaces.IStatisticsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.interfaces.IStatisticsPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, info, battleResult)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.interfaces.IStatisticsPacker"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.interfaces.ITooltipPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "packTooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.interfaces.ITooltipPacker.packTooltip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.interfaces.ITooltipPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.presenters.packers.interfaces.IStatisticsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.interfaces.IStatisticsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.interfaces.IStatisticsPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.interfaces.ICurrencyPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.interfaces.ICurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.interfaces.ICurrencyPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.interfaces - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.presenters.packers.interfaces.ITooltipPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.interfaces.ITooltipPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.interfaces.ITooltipPacker.packTooltip (Runtime class dictionary)
- gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker.updateModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker.packModel (Runtime class dictionary)