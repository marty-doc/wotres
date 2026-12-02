# gui.impl.pub.view_impl_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.pub.view_impl_helpers
- **Objects:** 9
- **Updated:** 2026-12-02 11:14:18

## Objects

### gui.impl.pub.view_impl_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/pub/view_impl_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "SoftException", 
    "ToolTipWindow", 
    "_logger", 
    "absolute_import", 
    "createBackportContextMenuWindow", 
    "createParamTooltipWindow", 
    "createWulfTooltipWindow", 
    "dependency", 
    "json", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl_helpers.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.pub.view_impl_helpers.ToolTipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onReady", 
    "_posX", 
    "_posY", 
    "move"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.pub.view_impl_helpers.ToolTipWindow._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl_helpers.ToolTipWindow"
}

### gui.impl.pub.view_impl_helpers.ToolTipWindow.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl_helpers.ToolTipWindow"
}

### gui.impl.pub.view_impl_helpers._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.pub.view_impl_helpers.createBackportContextMenuWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.pub.view_impl_helpers.createParamTooltipWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.pub.view_impl_helpers.createWulfTooltipWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.pub.view_impl_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.pub.view_impl_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.pub.view_impl_helpers.ToolTipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.view_impl_helpers.ToolTipWindow - **DECLARES_METHOD** -> gui.impl.pub.view_impl_helpers.ToolTipWindow.move (Runtime class dictionary)
- gui.impl.pub.view_impl_helpers.ToolTipWindow - **DECLARES_METHOD** -> gui.impl.pub.view_impl_helpers.ToolTipWindow._onReady (Runtime class dictionary)
- gui.impl.pub.view_impl_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.pub.view_impl_helpers - **IMPORTS** -> json (Runtime module namespace reference)
- gui.impl.pub.view_impl_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.pub.view_impl_helpers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)