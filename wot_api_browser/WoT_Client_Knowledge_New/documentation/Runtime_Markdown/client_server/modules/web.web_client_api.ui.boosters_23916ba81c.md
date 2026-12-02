# web.web_client_api.ui.boosters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.ui.boosters
- **Objects:** 9
- **Updated:** 2026-12-02 11:23:46

## Objects

### web.web_client_api.ui.boosters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ui/boosters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BoostersWindowWebApiMixin", 
    "Field", 
    "W2CSchema", 
    "_OpenBoosterActivationWindow", 
    "absolute_import", 
    "shared_events", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.boosters.BoostersWindowWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "openBoosterActivationWindow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.boosters.BoostersWindowWebApiMixin.openBoosterActivationWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.boosters.BoostersWindowWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.boosters.Field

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

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.boosters.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.boosters.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.boosters.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.boosters.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.boosters.W2CSchema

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

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.boosters._OpenBoosterActivationWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "booster_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.boosters.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.web_client_api.ui.boosters.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.boosters - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- web.web_client_api.ui.boosters.BoostersWindowWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.boosters.BoostersWindowWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.boosters.BoostersWindowWebApiMixin.openBoosterActivationWindow (Runtime class dictionary)
- web.web_client_api.ui.boosters.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.boosters.Field - **DECLARES_METHOD** -> web.web_client_api.ui.boosters.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.boosters.Field - **DECLARES_METHOD** -> web.web_client_api.ui.boosters.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.boosters._OpenBoosterActivationWindow - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)