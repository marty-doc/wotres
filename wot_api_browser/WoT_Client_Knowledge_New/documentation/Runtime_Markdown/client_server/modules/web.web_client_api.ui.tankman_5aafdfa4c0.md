# web.web_client_api.ui.tankman

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.ui.tankman
- **Objects:** 12
- **Updated:** 2026-12-02 11:23:48

## Objects

### web.web_client_api.ui.tankman

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ui/tankman.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "Field", 
    "OpenTankmanWebApiMixin", 
    "W2CSchema", 
    "_RecruitIDSchema", 
    "_tankManTokenValidator", 
    "absolute_import", 
    "basestring", 
    "getRecruitInfo", 
    "server_events", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.tankman.Field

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

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.tankman.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.tankman.Field"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.tankman.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.tankman.Field"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.tankman.OpenTankmanWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "openRecruitingWindow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.tankman.OpenTankmanWebApiMixin.openRecruitingWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.tankman.OpenTankmanWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### web.web_client_api.ui.tankman.W2CSchema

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

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.tankman._RecruitIDSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "recruit_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.tankman._tankManTokenValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.tankman.basestring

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### web.web_client_api.ui.tankman.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.tankman.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- web.web_client_api.ui.tankman.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.tankman.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.tankman.OpenTankmanWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.tankman.OpenTankmanWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.tankman.OpenTankmanWebApiMixin.openRecruitingWindow (Runtime class dictionary)
- web.web_client_api.ui.tankman._RecruitIDSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.tankman.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.tankman.Field - **DECLARES_METHOD** -> web.web_client_api.ui.tankman.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.tankman.Field - **DECLARES_METHOD** -> web.web_client_api.ui.tankman.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.tankman - **IMPORTS** -> gui.server_events.events_dispatcher (Runtime module namespace reference)