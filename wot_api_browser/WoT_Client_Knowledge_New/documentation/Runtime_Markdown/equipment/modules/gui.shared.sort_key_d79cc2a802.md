# gui.shared.sort_key

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.sort_key
- **Objects:** 3
- **Updated:** 2026-12-02 11:17:09

## Objects

### gui.shared.sort_key

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/sort_key.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "SortKey"
  ]
}

**Additional Topics:** User Interface

### gui.shared.sort_key.SortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.sort_key.SortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.sort_key.SortKey"
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.sort_key.SortKey - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.sort_key.SortKey - **DECLARES_METHOD** -> gui.shared.sort_key.SortKey._cmp (Runtime class dictionary)