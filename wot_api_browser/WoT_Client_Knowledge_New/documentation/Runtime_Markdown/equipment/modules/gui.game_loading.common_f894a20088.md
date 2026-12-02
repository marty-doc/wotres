# gui.game_loading.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_loading.common
- **Objects:** 5
- **Updated:** 2026-12-02 11:05:39

## Objects

### gui.game_loading.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_logger", 
    "deleteFile", 
    "json", 
    "loadDictFromJsonFile", 
    "logging", 
    "os", 
    "saveDictToJsonFile", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.common._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.game_loading.common.deleteFile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_loading.common.loadDictFromJsonFile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_loading.common.saveDictToJsonFile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filePath, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.game_loading.common - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_loading.common - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.common - **IMPORTS** -> json (Runtime module namespace reference)
- gui.game_loading.common - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.common - **IMPORTS** -> os (Runtime module namespace reference)