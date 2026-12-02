# frontline.gui.bonus

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.bonus
- **Objects:** 9
- **Updated:** 2026-12-02 10:59:08

## Objects

### frontline.gui.bonus

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/bonus.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EPIC_SELECT_BONUS_NAME", 
    "EPIC_SKILL_TOKEN_NAME", 
    "FrontlineSkillBonus", 
    "IntegralBonus", 
    "absolute_import", 
    "isBonusesEqual", 
    "mergeSelectable", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.bonus.EPIC_SELECT_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

epicSelectToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### frontline.gui.bonus.EPIC_SKILL_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

abilityToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.bonus.FrontlineSkillBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.bonus.IntegralBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "formatValue", 
    "getCount"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.bonus.IntegralBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.bonus.IntegralBonus"
}

**Additional Topics:** User Interface

### frontline.gui.bonus.IntegralBonus.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.bonus.IntegralBonus"
}

**Additional Topics:** User Interface

### frontline.gui.bonus.isBonusesEqual

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (lhv, rhv)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.bonus.mergeSelectable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (frontlineLevel, startLvl, endLvl, bonuses, bonusesByLvl)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- frontline.gui.bonus.FrontlineSkillBonus - **INHERITS** -> gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- frontline.gui.bonus - **IMPORTS** -> typing (Runtime module namespace reference)
- frontline.gui.bonus.IntegralBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- frontline.gui.bonus.IntegralBonus - **DECLARES_METHOD** -> frontline.gui.bonus.IntegralBonus.getCount (Runtime class dictionary)
- frontline.gui.bonus.IntegralBonus - **DECLARES_METHOD** -> frontline.gui.bonus.IntegralBonus.formatValue (Runtime class dictionary)