# gui.event_boards.settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.event_boards.settings
- **Objects:** 7
- **Updated:** 2026-12-02 11:05:03

## Objects

### gui.event_boards.settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/event_boards/settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_EventBoardSettings", 
    "_settings", 
    "expandGroup", 
    "isGroupMinimized"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.settings._EventBoardSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "isGroupMinimized", 
    "updateExpanded"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.settings._EventBoardSettings.isGroupMinimized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.settings._EventBoardSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.settings._EventBoardSettings.updateExpanded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.settings._EventBoardSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.settings._settings

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_EventBoardSettings__minimized", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.event_boards.settings._EventBoardSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.settings.expandGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, isExpanded)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.settings.isGroupMinimized

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.event_boards.settings - **EXPOSES_RUNTIME_INSTANCE** -> gui.event_boards.settings._EventBoardSettings (Instance found in module global namespace)
- gui.event_boards.settings._EventBoardSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.settings._EventBoardSettings - **DECLARES_METHOD** -> gui.event_boards.settings._EventBoardSettings.updateExpanded (Runtime class dictionary)
- gui.event_boards.settings._EventBoardSettings - **DECLARES_METHOD** -> gui.event_boards.settings._EventBoardSettings.isGroupMinimized (Runtime class dictionary)