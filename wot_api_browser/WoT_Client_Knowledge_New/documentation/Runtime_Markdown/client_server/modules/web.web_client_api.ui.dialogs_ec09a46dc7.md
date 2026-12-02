# web.web_client_api.ui.dialogs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.ui.dialogs
- **Objects:** 15
- **Updated:** 2026-12-02 11:23:47

## Objects

### web.web_client_api.ui.dialogs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ui/dialogs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DialogButtons", 
    "DialogsWebApiMixin", 
    "Field", 
    "W2CSchema", 
    "WebCommandException", 
    "_DialogSchema", 
    "_dialogButtonsValidator", 
    "absolute_import", 
    "adisp", 
    "basestring", 
    "first", 
    "showPreformattedDialog", 
    "w2c", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.dialogs.DialogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.dialogs.DialogsWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "showDialog"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.dialogs.DialogsWebApiMixin.showDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.dialogs.DialogsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.dialogs.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.dialogs.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.dialogs.Field"
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.dialogs.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.dialogs.Field"
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.dialogs.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.dialogs.WebCommandException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### web.web_client_api.ui.dialogs._DialogSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "btnDownSounds", 
    "buttons", 
    "focusedButton", 
    "message", 
    "preset", 
    "title"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.dialogs._dialogButtonsValidator

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.dialogs.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### web.web_client_api.ui.dialogs.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.dialogs.showPreformattedDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.dialogs.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- web.web_client_api.ui.dialogs - **IMPORTS** -> adisp (Runtime module namespace reference)
- web.web_client_api.ui.dialogs.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.dialogs.WebCommandException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.ui.dialogs.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.dialogs.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ui.dialogs.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.dialogs.Field - **DECLARES_METHOD** -> web.web_client_api.ui.dialogs.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.dialogs.Field - **DECLARES_METHOD** -> web.web_client_api.ui.dialogs.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.dialogs._DialogSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.dialogs - **IMPORTS** -> wg_async (Runtime module namespace reference)
- web.web_client_api.ui.dialogs.DialogsWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.dialogs.DialogsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.dialogs.DialogsWebApiMixin.showDialog (Runtime class dictionary)