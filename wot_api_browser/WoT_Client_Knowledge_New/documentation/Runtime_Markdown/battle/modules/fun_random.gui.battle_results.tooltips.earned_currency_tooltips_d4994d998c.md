# fun_random.gui.battle_results.tooltips.earned_currency_tooltips

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/fun_random.gui.battle_results.tooltips.earned_currency_tooltips
- **Objects:** 21
- **Updated:** 2026-12-02 10:59:23

## Objects

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/battle_results/tooltips/earned_currency_tooltips.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CurrenciesConstants", 
    "CurrencyType", 
    "FunCreditsPacker", 
    "FunCrystalsPacker", 
    "FunEarnedCurrencyTooltipsPacker", 
    "FunGoldPacker", 
    "FunTmenXpPacker", 
    "FunXpPacker", 
    "ITooltipPacker", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.CurrenciesConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COMMON_CURRENCY", 
    "CREDITS", 
    "CRYSTAL", 
    "FREE_XP", 
    "GOLD", 
    "MULTY_FREE_XP", 
    "MULTY_XP", 
    "TMEN_XP", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.CurrencyType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTALS", 
    "FREE_XP", 
    "GOLD", 
    "TANKMEN_XP", 
    "XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.CurrencyType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.CurrencyType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCreditsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.credits_packer.CreditsPacker"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCreditsPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCreditsPacker"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCrystalsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCrystalsPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCrystalsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunEarnedCurrencyTooltipsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_CURRENCY_VALUES_PACKERS", 
    "packTooltip"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.ITooltipPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunEarnedCurrencyTooltipsPacker.packTooltip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunEarnedCurrencyTooltipsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_EARNED", 
    "_getExtractors", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EARNED", 
    "_TOTAL", 
    "_getEarnedConfig", 
    "_getExtractors", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunXpPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.xp_packer.XpPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunXpPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunXpPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.ITooltipPacker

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.ITooltipPacker.packTooltip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.ITooltipPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCreditsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.credits_packer.CreditsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCreditsPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCreditsPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker._getEarnedConfig (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCrystalsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCrystalsPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCrystalsPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunXpPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.xp_packer.XpPacker (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunXpPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunXpPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunEarnedCurrencyTooltipsPacker - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.ITooltipPacker (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunEarnedCurrencyTooltipsPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunEarnedCurrencyTooltipsPacker.packTooltip (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.CurrencyType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.CurrencyType - **DECLARES_METHOD** -> fun_random.gui.battle_results.tooltips.earned_currency_tooltips.CurrencyType._member_type_ (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.ITooltipPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.ITooltipPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.tooltips.earned_currency_tooltips.ITooltipPacker.packTooltip (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.CurrenciesConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)