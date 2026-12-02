# items.readers.crewBooks_readers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/items.readers.crewBooks_readers
- **Objects:** 10
- **Updated:** 2026-12-02 11:20:15

## Objects

### items.readers.crewBooks_readers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/readers/crewBooks_readers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ResMgr", 
    "_copyPriceForItem", 
    "_readBookItem", 
    "_readBookTypeItem", 
    "_readCrewBooksCacheFromXMLSection", 
    "_readGroupTags", 
    "_readPriceForItem", 
    "_readPriceGroups", 
    "_xml", 
    "absolute_import", 
    "cb", 
    "crew_books_constants", 
    "intern", 
    "nations", 
    "os", 
    "readCrewBooksCacheFromXML", 
    "tankmen_components", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.readers.crewBooks_readers._copyPriceForItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pricesDest, sourceCompactDescr, destCompactDescr, itemNotInShop)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.crewBooks_readers._readBookItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pricesCache, cache, xmlCtx, section, storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.crewBooks_readers._readBookTypeItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pricesCache, cache, xmlCtx, section, storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.crewBooks_readers._readCrewBooksCacheFromXMLSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pricesCache, cache, xmlCtx, section, sectionName, storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### items.readers.crewBooks_readers._readGroupTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.crewBooks_readers._readPriceForItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pricesDest, xmlCtx, section, compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.crewBooks_readers._readPriceGroups

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pricesCache, cache, xmlCtx, section, sectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.crewBooks_readers.intern

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### items.readers.crewBooks_readers.readCrewBooksCacheFromXML

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pricesCache, cache, folder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- items.readers.crewBooks_readers - **IMPORTS** -> items.components.tankmen_components (Runtime module namespace reference)
- items.readers.crewBooks_readers - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- items.readers.crewBooks_readers - **IMPORTS** -> items.components.crew_books_components (Runtime module namespace reference)
- items.readers.crewBooks_readers - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- items.readers.crewBooks_readers - **IMPORTS** -> nations (Runtime module namespace reference)
- items.readers.crewBooks_readers - **IMPORTS** -> items.components.crew_books_constants (Runtime module namespace reference)
- items.readers.crewBooks_readers - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.readers.crewBooks_readers - **IMPORTS** -> os (Runtime module namespace reference)