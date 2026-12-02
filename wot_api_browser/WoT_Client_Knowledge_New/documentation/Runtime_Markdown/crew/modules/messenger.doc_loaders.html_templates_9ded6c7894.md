# messenger.doc_loaders.html_templates

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/messenger.doc_loaders.html_templates
- **Objects:** 20
- **Updated:** 2026-12-02 11:21:44

## Objects

### messenger.doc_loaders.html_templates

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/doc_loaders/html_templates.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "LOG_WARNING", 
    "MessageTemplates", 
    "NotificationGroup", 
    "NotificationPriorityLevel", 
    "_MessageTemplate", 
    "absolute_import", 
    "html_translation", 
    "loadForMessage", 
    "loadForOthers", 
    "templates", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.html_templates.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Social Features and Communication

### messenger.doc_loaders.html_templates.MessageTemplates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_make", 
    "_makeBgIconsData", 
    "_makeButtonData", 
    "format", 
    "groupID", 
    "lifeTime", 
    "priority"
  ], 
  "bases": [
    "helpers.html.templates.XMLCollection"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.html_templates.MessageTemplates._make

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.html_templates.MessageTemplates._makeBgIconsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.html_templates.MessageTemplates._makeButtonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sourceID, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.html_templates.MessageTemplates.format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.html_templates.MessageTemplates.groupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.html_templates.MessageTemplates.lifeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.html_templates.MessageTemplates.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.html_templates.NotificationGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "INFO", 
    "INVITE", 
    "OFFER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.doc_loaders.html_templates.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.doc_loaders.html_templates.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders.html_templates.NotificationPriorityLevel"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.doc_loaders.html_templates._MessageTemplate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "format", 
    "lifeTime"
  ], 
  "bases": [
    "helpers.html.templates.Template"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.html_templates._MessageTemplate.format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders.html_templates._MessageTemplate"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.html_templates._MessageTemplate.lifeTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.html_templates._MessageTemplate"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.html_templates.html_translation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.doc_loaders.html_templates.loadForMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, section, settings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.html_templates.loadForOthers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, section, settings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.html_templates.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

## Relationships

- messenger.doc_loaders.html_templates.MessageTemplates - **INHERITS** -> helpers.html.templates.XMLCollection (Runtime class __bases__)
- messenger.doc_loaders.html_templates.MessageTemplates - **DECLARES_METHOD** -> messenger.doc_loaders.html_templates.MessageTemplates.format (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates - **DECLARES_METHOD** -> messenger.doc_loaders.html_templates.MessageTemplates._make (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates - **DECLARES_METHOD** -> messenger.doc_loaders.html_templates.MessageTemplates._makeButtonData (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates - **DECLARES_METHOD** -> messenger.doc_loaders.html_templates.MessageTemplates.priority (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates - **DECLARES_METHOD** -> messenger.doc_loaders.html_templates.MessageTemplates.lifeTime (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates - **DECLARES_METHOD** -> messenger.doc_loaders.html_templates.MessageTemplates._makeBgIconsData (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates - **DECLARES_METHOD** -> messenger.doc_loaders.html_templates.MessageTemplates.groupID (Runtime class dictionary)
- messenger.doc_loaders.html_templates - **IMPORTS** -> helpers.html.templates (Runtime module namespace reference)
- messenger.doc_loaders.html_templates._MessageTemplate - **INHERITS** -> helpers.html.templates.Template (Runtime class __bases__)
- messenger.doc_loaders.html_templates._MessageTemplate - **DECLARES_METHOD** -> messenger.doc_loaders.html_templates._MessageTemplate.format (Runtime class dictionary)
- messenger.doc_loaders.html_templates._MessageTemplate - **DECLARES_PROPERTY** -> messenger.doc_loaders.html_templates._MessageTemplate.lifeTime (Runtime property descriptor)
- messenger.doc_loaders.html_templates.NotificationGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.doc_loaders.html_templates.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.doc_loaders.html_templates.NotificationPriorityLevel - **DECLARES_METHOD** -> messenger.doc_loaders.html_templates.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)