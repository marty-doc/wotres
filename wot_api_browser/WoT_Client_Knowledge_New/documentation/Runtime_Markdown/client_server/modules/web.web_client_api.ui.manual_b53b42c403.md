# web.web_client_api.ui.manual

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.ui.manual
- **Objects:** 18
- **Updated:** 2026-12-02 11:23:47

## Objects

### web.web_client_api.ui.manual

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ui/manual.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "Field", 
    "IManualController", 
    "ManualPageWebApiMixin", 
    "W2CSchema", 
    "_OpenManualWindowSchema", 
    "_chapterIndexValidator", 
    "absolute_import", 
    "dependency", 
    "getPagesIndexesList", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.manual.Field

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

### web.web_client_api.ui.manual.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.manual.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.manual.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.manual.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.manual.IManualController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "getNewContentCount", 
    "getView", 
    "isActivated", 
    "pageFilter", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.manual.IManualController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.manual.IManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.manual.IManualController.getNewContentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.manual.IManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.manual.IManualController.getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.manual.IManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### web.web_client_api.ui.manual.IManualController.isActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.manual.IManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.manual.IManualController.pageFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pageType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.manual.IManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.manual.IManualController.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.manual.IManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.manual.ManualPageWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "manualController", 
    "openManualPage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.manual.ManualPageWebApiMixin.openManualPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.manual.ManualPageWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.manual.W2CSchema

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

### web.web_client_api.ui.manual._OpenManualWindowSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "chapter_index", 
    "ignore_chapter"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### web.web_client_api.ui.manual._chapterIndexValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.manual.getPagesIndexesList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filterFunction)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.manual.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.web_client_api.ui.manual.IManualController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.ui.manual.IManualController - **DECLARES_METHOD** -> web.web_client_api.ui.manual.IManualController.getView (Runtime class dictionary)
- web.web_client_api.ui.manual.IManualController - **DECLARES_METHOD** -> web.web_client_api.ui.manual.IManualController.getNewContentCount (Runtime class dictionary)
- web.web_client_api.ui.manual.IManualController - **DECLARES_METHOD** -> web.web_client_api.ui.manual.IManualController.isActivated (Runtime class dictionary)
- web.web_client_api.ui.manual.IManualController - **DECLARES_METHOD** -> web.web_client_api.ui.manual.IManualController.show (Runtime class dictionary)
- web.web_client_api.ui.manual.IManualController - **DECLARES_METHOD** -> web.web_client_api.ui.manual.IManualController.clear (Runtime class dictionary)
- web.web_client_api.ui.manual.IManualController - **DECLARES_METHOD** -> web.web_client_api.ui.manual.IManualController.pageFilter (Runtime class dictionary)
- web.web_client_api.ui.manual.ManualPageWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.manual.ManualPageWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.manual.ManualPageWebApiMixin.openManualPage (Runtime class dictionary)
- web.web_client_api.ui.manual.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.manual.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.manual.Field - **DECLARES_METHOD** -> web.web_client_api.ui.manual.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.manual.Field - **DECLARES_METHOD** -> web.web_client_api.ui.manual.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.manual - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.ui.manual._OpenManualWindowSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)