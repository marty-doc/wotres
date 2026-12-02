# future.moves

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/future.moves
- **Objects:** 2
- **Updated:** 2026-12-02 10:59:58

## Objects

### future.moves

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/future/moves/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "absolute_import", 
    "html", 
    "http", 
    "import_top_level_modules", 
    "itertools", 
    "pickle", 
    "queue", 
    "sys", 
    "urllib"
  ]
}

### future.moves.import_top_level_modules

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- future.moves - **IMPORTS** -> future.moves.queue (Runtime module namespace reference)
- future.moves - **IMPORTS** -> future.moves.http (Runtime module namespace reference)
- future.moves - **IMPORTS** -> sys (Runtime module namespace reference)
- future.moves - **IMPORTS** -> future.moves.itertools (Runtime module namespace reference)
- future.moves - **IMPORTS** -> future.moves.html (Runtime module namespace reference)
- future.moves - **IMPORTS** -> future.moves.urllib (Runtime module namespace reference)
- future.moves - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)