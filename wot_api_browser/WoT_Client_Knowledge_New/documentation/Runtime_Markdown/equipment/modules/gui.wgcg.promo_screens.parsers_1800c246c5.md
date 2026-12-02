# gui.wgcg.promo_screens.parsers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgcg.promo_screens.parsers
- **Objects:** 7
- **Updated:** 2026-12-02 11:17:57

## Objects

### gui.wgcg.promo_screens.parsers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgcg/promo_screens/parsers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "PromoDataParser"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.promo_screens.parsers.PromoDataParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ALL_FIELDS_MAP", 
    "_BOOL_FIELDS", 
    "_DATA_FIELDS_MAP", 
    "_DATA_FIELD_NAME", 
    "_INT64_FIELDS", 
    "_INT_FIELDS", 
    "_PromoDataParser__abstractParse", 
    "_PromoDataParser__extractFromArray", 
    "_PromoDataParser__extractFromXML", 
    "parse", 
    "parseXML"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.promo_screens.parsers.PromoDataParser._PromoDataParser__abstractParse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data, extractor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.parsers.PromoDataParser"
}

**Additional Topics:** User Interface

### gui.wgcg.promo_screens.parsers.PromoDataParser._PromoDataParser__extractFromArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.parsers.PromoDataParser"
}

**Additional Topics:** User Interface

### gui.wgcg.promo_screens.parsers.PromoDataParser._PromoDataParser__extractFromXML

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.parsers.PromoDataParser"
}

**Additional Topics:** User Interface

### gui.wgcg.promo_screens.parsers.PromoDataParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.parsers.PromoDataParser"
}

**Additional Topics:** User Interface

### gui.wgcg.promo_screens.parsers.PromoDataParser.parseXML

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.parsers.PromoDataParser"
}

**Additional Topics:** User Interface

## Relationships

- gui.wgcg.promo_screens.parsers.PromoDataParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.promo_screens.parsers.PromoDataParser - **DECLARES_METHOD** -> gui.wgcg.promo_screens.parsers.PromoDataParser.parseXML (Runtime class dictionary)
- gui.wgcg.promo_screens.parsers.PromoDataParser - **DECLARES_METHOD** -> gui.wgcg.promo_screens.parsers.PromoDataParser._PromoDataParser__abstractParse (Runtime class dictionary)
- gui.wgcg.promo_screens.parsers.PromoDataParser - **DECLARES_METHOD** -> gui.wgcg.promo_screens.parsers.PromoDataParser.parse (Runtime class dictionary)
- gui.wgcg.promo_screens.parsers.PromoDataParser - **DECLARES_METHOD** -> gui.wgcg.promo_screens.parsers.PromoDataParser._PromoDataParser__extractFromArray (Runtime class dictionary)
- gui.wgcg.promo_screens.parsers.PromoDataParser - **DECLARES_METHOD** -> gui.wgcg.promo_screens.parsers.PromoDataParser._PromoDataParser__extractFromXML (Runtime class dictionary)