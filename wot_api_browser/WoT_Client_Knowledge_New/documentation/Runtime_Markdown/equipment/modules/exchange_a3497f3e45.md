# exchange

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/exchange
- **Objects:** 1
- **Updated:** 2026-12-02 10:58:56

## Objects

### exchange

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/exchange/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "personal_discounts_constants", 
    "personal_discounts_helper", 
    "personal_discounts_parser", 
    "personal_discounts_validator"
  ]
}

## Relationships

- exchange - **IMPORTS** -> exchange.personal_discounts_constants (Runtime module namespace reference)
- exchange - **IMPORTS** -> exchange.personal_discounts_parser (Runtime module namespace reference)
- exchange - **IMPORTS** -> exchange.personal_discounts_validator (Runtime module namespace reference)
- exchange - **IMPORTS** -> exchange.personal_discounts_helper (Runtime module namespace reference)