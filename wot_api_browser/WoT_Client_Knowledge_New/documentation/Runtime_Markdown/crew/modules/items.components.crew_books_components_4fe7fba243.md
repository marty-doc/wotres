# items.components.crew_books_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/items.components.crew_books_components
- **Objects:** 15
- **Updated:** 2026-12-02 11:20:08

## Objects

### items.components.crew_books_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/components/crew_books_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CREW_BOOK_RARITY", 
    "CrewBook", 
    "CrewBookCacheType", 
    "CrewBooksCache", 
    "PriceGroup", 
    "absolute_import", 
    "items", 
    "nations"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_books_components.CREW_BOOK_RARITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL_TYPES", 
    "CREW_COMMON", 
    "CREW_EPIC", 
    "CREW_RARE", 
    "NO_NATION_TYPES", 
    "ORDER", 
    "PERSONAL", 
    "UNIVERSAL", 
    "UNIVERSAL_BROCHURE", 
    "UNIVERSAL_GUIDE"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_books_components.CrewBook

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "compactDescr", 
    "description", 
    "getExtensionLessIcon", 
    "getUserName", 
    "iconID", 
    "id", 
    "itemType", 
    "itemTypeName", 
    "level", 
    "name", 
    "nation", 
    "priceGroup", 
    "priceGroupTags", 
    "tags", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_books_components.CrewBook.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.crew_books_components.CrewBook"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_books_components.CrewBook.getExtensionLessIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.crew_books_components.CrewBook"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### items.components.crew_books_components.CrewBook.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.crew_books_components.CrewBook"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_books_components.CrewBook.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.crew_books_components.CrewBook"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_books_components.CrewBook.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.crew_books_components.CrewBook"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_books_components.CrewBookCacheType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CREW_BOOK", 
    "ITEM_GROUP", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_books_components.CrewBooksCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "books", 
    "getCrewBookExp", 
    "itemToPriceGroup", 
    "priceGroupNames", 
    "priceGroupTags", 
    "priceGroups", 
    "rarityGroups", 
    "validateBookPersonality", 
    "validateCrewBookNation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_books_components.CrewBooksCache.getCrewBookExp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.crew_books_components.CrewBooksCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.crew_books_components.CrewBooksCache.validateBookPersonality

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId, tmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.crew_books_components.CrewBooksCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### items.components.crew_books_components.CrewBooksCache.validateCrewBookNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.crew_books_components.CrewBooksCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### items.components.crew_books_components.PriceGroup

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

### items.components.crew_books_components.PriceGroup.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.crew_books_components.PriceGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- items.components.crew_books_components.PriceGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.crew_books_components.PriceGroup - **DECLARES_PROPERTY** -> items.components.crew_books_components.PriceGroup.compactDescr (Runtime property descriptor)
- items.components.crew_books_components.CrewBooksCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.crew_books_components.CrewBooksCache - **DECLARES_METHOD** -> items.components.crew_books_components.CrewBooksCache.validateBookPersonality (Runtime class dictionary)
- items.components.crew_books_components.CrewBooksCache - **DECLARES_METHOD** -> items.components.crew_books_components.CrewBooksCache.validateCrewBookNation (Runtime class dictionary)
- items.components.crew_books_components.CrewBooksCache - **DECLARES_METHOD** -> items.components.crew_books_components.CrewBooksCache.getCrewBookExp (Runtime class dictionary)
- items.components.crew_books_components - **IMPORTS** -> nations (Runtime module namespace reference)
- items.components.crew_books_components - **IMPORTS** -> items (Runtime module namespace reference)
- items.components.crew_books_components.CrewBook - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.crew_books_components.CrewBook - **DECLARES_PROPERTY** -> items.components.crew_books_components.CrewBook.itemTypeName (Runtime property descriptor)
- items.components.crew_books_components.CrewBook - **DECLARES_METHOD** -> items.components.crew_books_components.CrewBook.getExtensionLessIcon (Runtime class dictionary)
- items.components.crew_books_components.CrewBook - **DECLARES_PROPERTY** -> items.components.crew_books_components.CrewBook.level (Runtime property descriptor)
- items.components.crew_books_components.CrewBook - **DECLARES_PROPERTY** -> items.components.crew_books_components.CrewBook.compactDescr (Runtime property descriptor)
- items.components.crew_books_components.CrewBook - **DECLARES_METHOD** -> items.components.crew_books_components.CrewBook.getUserName (Runtime class dictionary)