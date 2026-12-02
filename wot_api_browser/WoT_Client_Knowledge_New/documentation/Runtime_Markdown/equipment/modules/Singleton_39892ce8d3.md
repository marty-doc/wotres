# Singleton

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Singleton
- **Objects:** 3
- **Updated:** 2026-12-02 10:57:05

## Objects

### Singleton

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Singleton.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Singleton", 
    "absolute_import", 
    "print_function"
  ]
}

### Singleton.Singleton

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_singleton_init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Singleton.Singleton._singleton_init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Singleton.Singleton"
}

## Relationships

- Singleton.Singleton - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Singleton.Singleton - **DECLARES_METHOD** -> Singleton.Singleton._singleton_init (Runtime class dictionary)