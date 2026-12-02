# tutorial.gui.commands

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial.gui.commands
- **Objects:** 15
- **Updated:** 2026-12-02 11:23:10

## Objects

### tutorial.gui.commands

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/gui/commands.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "GUICommand", 
    "GUICommandsFactory", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "_PyDummyMethod", 
    "_PyInvokeMethod", 
    "_PyNoGuiInvokeMethod", 
    "absolute_import", 
    "g_tutorialWeaver", 
    "types"
  ]
}

**Additional Topics:** User Interface

### tutorial.gui.commands.GUICommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "invoke"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### tutorial.gui.commands.GUICommand.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, cmdData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.commands.GUICommand"
}

**Additional Topics:** User Interface

### tutorial.gui.commands.GUICommandsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_factory", 
    "invoke"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### tutorial.gui.commands.GUICommandsFactory._factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmdType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.commands.GUICommandsFactory"
}

**Additional Topics:** User Interface

### tutorial.gui.commands.GUICommandsFactory.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, root, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.commands.GUICommandsFactory"
}

**Additional Topics:** User Interface

### tutorial.gui.commands.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### tutorial.gui.commands.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### tutorial.gui.commands._PyDummyMethod

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "invoke"
  ], 
  "bases": [
    "tutorial.gui.commands.GUICommand"
  ]
}

**Additional Topics:** User Interface

### tutorial.gui.commands._PyDummyMethod.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, cmdData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.commands._PyDummyMethod"
}

**Additional Topics:** User Interface

### tutorial.gui.commands._PyInvokeMethod

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_py_searchMethod", 
    "invoke"
  ], 
  "bases": [
    "tutorial.gui.commands.GUICommand"
  ]
}

**Additional Topics:** User Interface

### tutorial.gui.commands._PyInvokeMethod._py_searchMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, cmdData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.commands._PyInvokeMethod"
}

**Additional Topics:** User Interface

### tutorial.gui.commands._PyInvokeMethod.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, cmdData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.commands._PyInvokeMethod"
}

**Additional Topics:** User Interface

### tutorial.gui.commands._PyNoGuiInvokeMethod

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "invoke"
  ], 
  "bases": [
    "tutorial.gui.commands.GUICommand"
  ]
}

**Additional Topics:** User Interface

### tutorial.gui.commands._PyNoGuiInvokeMethod.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, cmdData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.commands._PyNoGuiInvokeMethod"
}

**Additional Topics:** User Interface

## Relationships

- tutorial.gui.commands.GUICommandsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.commands.GUICommandsFactory - **DECLARES_METHOD** -> tutorial.gui.commands.GUICommandsFactory.invoke (Runtime class dictionary)
- tutorial.gui.commands.GUICommandsFactory - **DECLARES_METHOD** -> tutorial.gui.commands.GUICommandsFactory._factory (Runtime class dictionary)
- tutorial.gui.commands.GUICommand - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.commands.GUICommand - **DECLARES_METHOD** -> tutorial.gui.commands.GUICommand.invoke (Runtime class dictionary)
- tutorial.gui.commands._PyNoGuiInvokeMethod - **INHERITS** -> tutorial.gui.commands.GUICommand (Runtime class __bases__)
- tutorial.gui.commands._PyNoGuiInvokeMethod - **DECLARES_METHOD** -> tutorial.gui.commands._PyNoGuiInvokeMethod.invoke (Runtime class dictionary)
- tutorial.gui.commands._PyInvokeMethod - **INHERITS** -> tutorial.gui.commands.GUICommand (Runtime class __bases__)
- tutorial.gui.commands._PyInvokeMethod - **DECLARES_METHOD** -> tutorial.gui.commands._PyInvokeMethod._py_searchMethod (Runtime class dictionary)
- tutorial.gui.commands._PyInvokeMethod - **DECLARES_METHOD** -> tutorial.gui.commands._PyInvokeMethod.invoke (Runtime class dictionary)
- tutorial.gui.commands._PyDummyMethod - **INHERITS** -> tutorial.gui.commands.GUICommand (Runtime class __bases__)
- tutorial.gui.commands._PyDummyMethod - **DECLARES_METHOD** -> tutorial.gui.commands._PyDummyMethod.invoke (Runtime class dictionary)
- tutorial.gui.commands - **IMPORTS** -> types (Runtime module namespace reference)