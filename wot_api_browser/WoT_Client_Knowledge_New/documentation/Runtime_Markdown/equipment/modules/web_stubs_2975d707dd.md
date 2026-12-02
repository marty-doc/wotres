# web_stubs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/web_stubs
- **Objects:** 3
- **Updated:** 2026-12-02 11:23:49

## Objects

### web_stubs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/web_stubs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "i18n"
  ]
}

### web_stubs.i18n

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "makeString"
  ], 
  "bases": []
}

### web_stubs.i18n.makeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web_stubs.i18n"
}

## Relationships

- web_stubs.i18n - **DECLARES_METHOD** -> web_stubs.i18n.makeString (Runtime class dictionary)