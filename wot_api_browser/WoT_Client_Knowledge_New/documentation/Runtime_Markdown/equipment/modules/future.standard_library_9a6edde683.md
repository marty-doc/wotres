# future.standard_library

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/future.standard_library
- **Objects:** 27
- **Updated:** 2026-12-02 11:00:01

## Objects

### future.standard_library

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "MOVES", 
    "PY2", 
    "PY3", 
    "RENAMES", 
    "REPLACED_MODULES", 
    "RenameImport", 
    "TOP_LEVEL_MODULES", 
    "_formatter", 
    "_handler", 
    "absolute_import", 
    "cache_py2_modules", 
    "contextlib", 
    "copy", 
    "detect_hooks", 
    "disable_hooks", 
    "division", 
    "enable_hooks", 
    "exclude_local_folder_imports", 
    "flog", 
    "from_import", 
    "hooks", 
    "imp", 
    "import_", 
    "import_top_level_modules", 
    "install_aliases", 
    "install_hooks", 
    "is_py2_stdlib_module", 
    "logging", 
    "os", 
    "print_function", 
    "remove_hooks", 
    "restore_sys_modules", 
    "scrub_future_sys_modules", 
    "scrub_py2_sys_modules", 
    "suspend_hooks", 
    "sys"
  ]
}

### future.standard_library.PY2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### future.standard_library.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### future.standard_library.RenameImport

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "RENAMER", 
    "_find_and_load_module", 
    "find_module", 
    "load_module"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.standard_library.RenameImport._find_and_load_module

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.standard_library.RenameImport"
}

### future.standard_library.RenameImport.find_module

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.standard_library.RenameImport"
}

### future.standard_library.RenameImport.load_module

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.standard_library.RenameImport"
}

### future.standard_library._formatter

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_fmt", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "datefmt", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "logging.Formatter"
}

### future.standard_library._handler

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "lock", 
      "type": "threading._RLock"
    }, 
    {
      "name": "_name", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "formatter", 
      "type": "logging.Formatter"
    }, 
    {
      "name": "stream", 
      "type": "BigWorld.PyOutputStream"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "logging.StreamHandler"
}

**Additional Topics:** Events and Handlers

### future.standard_library.cache_py2_modules

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.standard_library.detect_hooks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Detection and Visibility

### future.standard_library.disable_hooks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.standard_library.enable_hooks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.standard_library.exclude_local_folder_imports

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.standard_library.flog

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### future.standard_library.from_import

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (module_name, *symbol_names, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.standard_library.hooks

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.standard_library.import_

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.standard_library.import_top_level_modules

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.standard_library.install_aliases

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.standard_library.install_hooks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.standard_library.is_py2_stdlib_module

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (m)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.standard_library.remove_hooks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (scrub_sys_modules=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.standard_library.restore_sys_modules

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (scrubbed)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### future.standard_library.scrub_future_sys_modules

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.standard_library.scrub_py2_sys_modules

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.standard_library.suspend_hooks

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- future.standard_library.RenameImport - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.standard_library.RenameImport - **DECLARES_METHOD** -> future.standard_library.RenameImport.load_module (Runtime class dictionary)
- future.standard_library.RenameImport - **DECLARES_METHOD** -> future.standard_library.RenameImport.find_module (Runtime class dictionary)
- future.standard_library.RenameImport - **DECLARES_METHOD** -> future.standard_library.RenameImport._find_and_load_module (Runtime class dictionary)
- future.standard_library - **IMPORTS** -> sys (Runtime module namespace reference)
- future.standard_library - **IMPORTS** -> copy (Runtime module namespace reference)
- future.standard_library.exclude_local_folder_imports - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.standard_library - **EXPOSES_RUNTIME_INSTANCE** -> logging.StreamHandler (Instance found in module global namespace)
- future.standard_library - **IMPORTS** -> logging (Runtime module namespace reference)
- future.standard_library - **EXPOSES_RUNTIME_INSTANCE** -> logging.Formatter (Instance found in module global namespace)
- future.standard_library - **IMPORTS** -> os (Runtime module namespace reference)
- future.standard_library.suspend_hooks - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.standard_library - **IMPORTS** -> imp (Runtime module namespace reference)
- future.standard_library.hooks - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.standard_library - **IMPORTS** -> contextlib (Runtime module namespace reference)
- future.standard_library - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)