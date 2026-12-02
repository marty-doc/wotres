# items.components.crew_skins_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/items.components.crew_skins_constants
- **Objects:** 10
- **Updated:** 2026-12-02 11:20:08

## Objects

### items.components.crew_skins_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/components/crew_skins_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CREW_SKINS_PRICE_GROUPS_XML_FILE", 
    "CREW_SKINS_XML_FILE", 
    "CREW_SKIN_PROPERTIES_MASKS", 
    "CREW_SKIN_RARITY", 
    "CrewSkinType", 
    "NO_CREW_SKIN_ID", 
    "NO_CREW_SKIN_SOUND_SET", 
    "TANKMAN_SEX"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_skins_constants.CREW_SKINS_PRICE_GROUPS_XML_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

priceGroups.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_skins_constants.CREW_SKINS_XML_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

crewSkins.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_skins_constants.CREW_SKIN_PROPERTIES_MASKS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "EMPTY_MASK", 
    "NATION", 
    "SEX"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_skins_constants.CREW_SKIN_RARITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "EPIC", 
    "RARE"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_skins_constants.CrewSkinType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CREW_SKIN", 
    "ITEM_GROUP", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_skins_constants.NO_CREW_SKIN_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_skins_constants.NO_CREW_SKIN_SOUND_SET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_skins_constants.TANKMAN_SEX

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "AVAILABLE", 
    "FEMALE", 
    "MALE", 
    "NONE", 
    "getTankmanSex"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### items.components.crew_skins_constants.TANKMAN_SEX.getTankmanSex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tmanDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.crew_skins_constants.TANKMAN_SEX"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- items.components.crew_skins_constants.TANKMAN_SEX - **DECLARES_METHOD** -> items.components.crew_skins_constants.TANKMAN_SEX.getTankmanSex (Runtime class dictionary)