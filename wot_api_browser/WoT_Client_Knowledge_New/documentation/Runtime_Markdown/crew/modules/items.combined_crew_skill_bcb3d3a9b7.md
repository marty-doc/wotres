# items.combined_crew_skill

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/items.combined_crew_skill
- **Objects:** 7
- **Updated:** 2026-12-02 11:20:05

## Objects

### items.combined_crew_skill

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/combined_crew_skill.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CombinedCrewSkill", 
    "Optional", 
    "absolute_import", 
    "round_py2_style_int", 
    "tankmen"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.combined_crew_skill.CombinedCrewSkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_floatLevel", 
    "boosterMultiplier", 
    "hasActiveTankmanForBooster", 
    "isActive", 
    "isTankmanActive", 
    "level", 
    "levelIncrease", 
    "skillsEfficiency", 
    "tankmanLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.combined_crew_skill.CombinedCrewSkill._floatLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.combined_crew_skill.CombinedCrewSkill"
}

**Additional Topics:** Equipment and Consumables

### items.combined_crew_skill.CombinedCrewSkill.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.combined_crew_skill.CombinedCrewSkill"
}

**Additional Topics:** Equipment and Consumables

### items.combined_crew_skill.CombinedCrewSkill.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.combined_crew_skill.CombinedCrewSkill"
}

**Additional Topics:** Equipment and Consumables

### items.combined_crew_skill.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.combined_crew_skill.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

## Relationships

- items.combined_crew_skill.CombinedCrewSkill - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.combined_crew_skill.CombinedCrewSkill - **DECLARES_PROPERTY** -> items.combined_crew_skill.CombinedCrewSkill.level (Runtime property descriptor)
- items.combined_crew_skill.CombinedCrewSkill - **DECLARES_METHOD** -> items.combined_crew_skill.CombinedCrewSkill._floatLevel (Runtime class dictionary)
- items.combined_crew_skill.CombinedCrewSkill - **DECLARES_PROPERTY** -> items.combined_crew_skill.CombinedCrewSkill.isActive (Runtime property descriptor)
- items.combined_crew_skill - **IMPORTS** -> items.tankmen (Runtime module namespace reference)