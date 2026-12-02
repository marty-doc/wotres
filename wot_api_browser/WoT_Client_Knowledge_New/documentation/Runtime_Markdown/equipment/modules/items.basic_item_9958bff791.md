# items.basic_item

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.basic_item
- **Objects:** 12
- **Updated:** 2026-12-02 11:20:05

## Objects

### items.basic_item

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/basic_item.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BasicItem", 
    "ITEM_TYPE_NAMES", 
    "_LONG_DESCR_PROPERTY", 
    "_SHORT_DESCR_PROPERTY", 
    "absolute_import", 
    "component_constants", 
    "legacy_stuff", 
    "shared_components"
  ]
}

### items.basic_item.BasicItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_getDescription", 
    "compactDescr", 
    "copy", 
    "description", 
    "i18n", 
    "id", 
    "itemTypeName", 
    "longDescriptionSpecial", 
    "name", 
    "shortDescriptionSpecial", 
    "shortUserString", 
    "tags", 
    "typeID", 
    "userString"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

### items.basic_item.BasicItem._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.basic_item.BasicItem"
}

### items.basic_item.BasicItem.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.basic_item.BasicItem"
}

### items.basic_item.BasicItem.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.basic_item.BasicItem"
}

### items.basic_item.BasicItem.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.basic_item.BasicItem"
}

### items.basic_item.BasicItem.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.basic_item.BasicItem"
}

### items.basic_item.BasicItem.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.basic_item.BasicItem"
}

### items.basic_item.BasicItem.shortUserString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.basic_item.BasicItem"
}

### items.basic_item.BasicItem.userString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.basic_item.BasicItem"
}

### items.basic_item._LONG_DESCR_PROPERTY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

longDescriptionSpecial

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### items.basic_item._SHORT_DESCR_PROPERTY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shortDescriptionSpecial

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

## Relationships

- items.basic_item - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- items.basic_item - **IMPORTS** -> items.components.shared_components (Runtime module namespace reference)
- items.basic_item - **IMPORTS** -> items.components.legacy_stuff (Runtime module namespace reference)
- items.basic_item.BasicItem - **INHERITS** -> items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.basic_item.BasicItem - **DECLARES_PROPERTY** -> items.basic_item.BasicItem.itemTypeName (Runtime property descriptor)
- items.basic_item.BasicItem - **DECLARES_PROPERTY** -> items.basic_item.BasicItem.description (Runtime property descriptor)
- items.basic_item.BasicItem - **DECLARES_PROPERTY** -> items.basic_item.BasicItem.shortUserString (Runtime property descriptor)
- items.basic_item.BasicItem - **DECLARES_METHOD** -> items.basic_item.BasicItem._getDescription (Runtime class dictionary)
- items.basic_item.BasicItem - **DECLARES_PROPERTY** -> items.basic_item.BasicItem.longDescriptionSpecial (Runtime property descriptor)
- items.basic_item.BasicItem - **DECLARES_PROPERTY** -> items.basic_item.BasicItem.userString (Runtime property descriptor)
- items.basic_item.BasicItem - **DECLARES_PROPERTY** -> items.basic_item.BasicItem.shortDescriptionSpecial (Runtime property descriptor)
- items.basic_item.BasicItem - **DECLARES_METHOD** -> items.basic_item.BasicItem.copy (Runtime class dictionary)