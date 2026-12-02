# items.components.crew_skins_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/items.components.crew_skins_components
- **Objects:** 12
- **Updated:** 2026-12-02 11:20:08

## Objects

### items.components.crew_skins_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/components/crew_skins_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CREW_SKIN_PROPERTIES_MASKS", 
    "CrewSkin", 
    "CrewSkinType", 
    "CrewSkinsCache", 
    "PriceGroup", 
    "TANKMAN_SEX", 
    "absolute_import", 
    "items", 
    "nations"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_skins_components.CREW_SKIN_PROPERTIES_MASKS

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

### items.components.crew_skins_components.CrewSkin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "compactDescr", 
    "description", 
    "firstNameID", 
    "historical", 
    "iconID", 
    "id", 
    "itemType", 
    "lastNameID", 
    "nation", 
    "priceGroup", 
    "priceGroupTags", 
    "rarity", 
    "realms", 
    "sex", 
    "soundSetID", 
    "tags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_skins_components.CrewSkin.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.crew_skins_components.CrewSkin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_skins_components.CrewSkinType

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

### items.components.crew_skins_components.CrewSkinsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_validateItem", 
    "itemToPriceGroup", 
    "priceGroupNames", 
    "priceGroupTags", 
    "priceGroups", 
    "skins", 
    "validateCrewSkin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_skins_components.CrewSkinsCache._validateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tmanDescr, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.crew_skins_components.CrewSkinsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### items.components.crew_skins_components.CrewSkinsCache.validateCrewSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanDescr, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.crew_skins_components.CrewSkinsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### items.components.crew_skins_components.PriceGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "compactDescr", 
    "id", 
    "itemType", 
    "name", 
    "notInShop", 
    "price", 
    "tags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_skins_components.PriceGroup.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.crew_skins_components.PriceGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_skins_components.TANKMAN_SEX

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

### items.components.crew_skins_components.TANKMAN_SEX.getTankmanSex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tmanDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.crew_skins_components.TANKMAN_SEX"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- items.components.crew_skins_components.CrewSkinsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.crew_skins_components.CrewSkinsCache - **DECLARES_METHOD** -> items.components.crew_skins_components.CrewSkinsCache._validateItem (Runtime class dictionary)
- items.components.crew_skins_components.CrewSkinsCache - **DECLARES_METHOD** -> items.components.crew_skins_components.CrewSkinsCache.validateCrewSkin (Runtime class dictionary)
- items.components.crew_skins_components.PriceGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.crew_skins_components.PriceGroup - **DECLARES_PROPERTY** -> items.components.crew_skins_components.PriceGroup.compactDescr (Runtime property descriptor)
- items.components.crew_skins_components - **IMPORTS** -> items (Runtime module namespace reference)
- items.components.crew_skins_components.TANKMAN_SEX - **DECLARES_METHOD** -> items.components.crew_skins_components.TANKMAN_SEX.getTankmanSex (Runtime class dictionary)
- items.components.crew_skins_components - **IMPORTS** -> nations (Runtime module namespace reference)
- items.components.crew_skins_components.CrewSkin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.crew_skins_components.CrewSkin - **DECLARES_PROPERTY** -> items.components.crew_skins_components.CrewSkin.compactDescr (Runtime property descriptor)