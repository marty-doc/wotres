# gui.game_loading.resources.cdn.history

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_loading.resources.cdn.history
- **Objects:** 22
- **Updated:** 2026-12-02 11:05:41

## Objects

### gui.game_loading.resources.cdn.history

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/resources/cdn/history.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ViewHistory", 
    "_g_viewHistory", 
    "_logger", 
    "createSequenceModel", 
    "deleteFile", 
    "dumpSequenceModel", 
    "generateKey", 
    "getOrCreateViewHistory", 
    "loadDictFromJsonFile", 
    "loggers", 
    "os", 
    "saveDictToJsonFile", 
    "saveViewHistory", 
    "typing"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.cdn.history.ViewHistory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_changed", 
    "_filePath", 
    "_history", 
    "_rawSelectedSequence", 
    "_selectedSequence", 
    "addSequenceSlideViewsCount", 
    "delete", 
    "deleteSelectedSequence", 
    "getSequenceSlideViewsCount", 
    "getSequenceViewsCount", 
    "load", 
    "removeSequenceFromHistory", 
    "save", 
    "selectSequence", 
    "selectedSequence"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.resources.cdn.history.ViewHistory._rawSelectedSequence

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.resources.cdn.history.ViewHistory.addSequenceSlideViewsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.resources.cdn.history.ViewHistory.delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.resources.cdn.history.ViewHistory.deleteSelectedSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.resources.cdn.history.ViewHistory.getSequenceSlideViewsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sequence, slide)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.resources.cdn.history.ViewHistory.getSequenceViewsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.resources.cdn.history.ViewHistory.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.resources.cdn.history.ViewHistory.removeSequenceFromHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.resources.cdn.history.ViewHistory.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.resources.cdn.history.ViewHistory.selectSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.resources.cdn.history.ViewHistory.selectedSequence

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.resources.cdn.history._logger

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

**Additional Topics:** Resources and Configuration, User Interface, Logging and Diagnostics

### gui.game_loading.resources.cdn.history.createSequenceModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface

### gui.game_loading.resources.cdn.history.deleteFile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.cdn.history.dumpSequenceModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface

### gui.game_loading.resources.cdn.history.generateKey

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.cdn.history.getOrCreateViewHistory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dirPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.resources.cdn.history.loadDictFromJsonFile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.cdn.history.saveDictToJsonFile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filePath, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.cdn.history.saveViewHistory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

## Relationships

- gui.game_loading.resources.cdn.history - **IMPORTS** -> gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.resources.cdn.history - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.resources.cdn.history - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.resources.cdn.history.ViewHistory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.history.ViewHistory - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.history.ViewHistory.load (Runtime class dictionary)
- gui.game_loading.resources.cdn.history.ViewHistory - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.history.ViewHistory.getSequenceViewsCount (Runtime class dictionary)
- gui.game_loading.resources.cdn.history.ViewHistory - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.history.ViewHistory.deleteSelectedSequence (Runtime class dictionary)
- gui.game_loading.resources.cdn.history.ViewHistory - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.history.ViewHistory.addSequenceSlideViewsCount (Runtime class dictionary)
- gui.game_loading.resources.cdn.history.ViewHistory - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.history.ViewHistory.selectedSequence (Runtime property descriptor)
- gui.game_loading.resources.cdn.history.ViewHistory - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.history.ViewHistory._rawSelectedSequence (Runtime property descriptor)
- gui.game_loading.resources.cdn.history.ViewHistory - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.history.ViewHistory.getSequenceSlideViewsCount (Runtime class dictionary)
- gui.game_loading.resources.cdn.history.ViewHistory - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.history.ViewHistory.selectSequence (Runtime class dictionary)
- gui.game_loading.resources.cdn.history.ViewHistory - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.history.ViewHistory.save (Runtime class dictionary)
- gui.game_loading.resources.cdn.history.ViewHistory - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.history.ViewHistory.removeSequenceFromHistory (Runtime class dictionary)
- gui.game_loading.resources.cdn.history.ViewHistory - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.history.ViewHistory.delete (Runtime class dictionary)
- gui.game_loading.resources.cdn.history - **IMPORTS** -> os (Runtime module namespace reference)