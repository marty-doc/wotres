# gui.app_loader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.app_loader
- **Objects:** 7
- **Updated:** 2026-12-02 11:03:49

## Objects

### gui.app_loader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/app_loader/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "app_getter", 
    "decorators", 
    "def_battle", 
    "def_lobby", 
    "getAppLoaderConfig", 
    "loader", 
    "observers", 
    "settings", 
    "sf_battle", 
    "sf_lobby", 
    "spaces"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.app_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "appLoader"
  ], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.def_battle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "appLoader"
  ], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.def_lobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "appLoader"
  ], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.getAppLoaderConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.app_loader.sf_battle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.sf_lobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.app_loader.sf_lobby - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.app_loader - **IMPORTS** -> gui.app_loader.decorators (Runtime module namespace reference)
- gui.app_loader - **IMPORTS** -> gui.app_loader.loader (Runtime module namespace reference)
- gui.app_loader - **IMPORTS** -> gui.app_loader.settings (Runtime module namespace reference)
- gui.app_loader.def_lobby - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.app_loader.app_getter - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.app_loader.sf_battle - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.app_loader - **IMPORTS** -> gui.app_loader.observers (Runtime module namespace reference)
- gui.app_loader - **IMPORTS** -> gui.app_loader.spaces (Runtime module namespace reference)
- gui.app_loader.def_battle - **INHERITS** -> __builtin__.property (Runtime class __bases__)