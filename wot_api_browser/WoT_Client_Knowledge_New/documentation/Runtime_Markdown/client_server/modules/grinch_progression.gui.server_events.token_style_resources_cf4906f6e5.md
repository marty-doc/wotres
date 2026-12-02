# grinch_progression.gui.server_events.token_style_resources

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/grinch_progression.gui.server_events.token_style_resources
- **Objects:** 10
- **Updated:** 2026-12-02 11:00:38

## Objects

### grinch_progression.gui.server_events.token_style_resources

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/gui/server_events/token_style_resources.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "GRINCH_TOKEN_STYLES", 
    "GrinchTokenStyleResources", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "getGrinchTokenDescription", 
    "getGrinchTokenImage", 
    "getGrinchTokenName", 
    "logging", 
    "registerGrinchTokenStyleResources", 
    "typing"
  ]
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Equipment and Consumables, Events and Handlers

### grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_styleID", 
    "getDescription", 
    "getImage", 
    "getTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Equipment and Consumables, Events and Handlers

### grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Equipment and Consumables, Events and Handlers

### grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources.getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Equipment and Consumables, Events and Handlers

### grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Equipment and Consumables, Events and Handlers

### grinch_progression.gui.server_events.token_style_resources._logger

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

**Additional Topics:** Resources and Configuration, Vehicle Customization, Equipment and Consumables, Events and Handlers

### grinch_progression.gui.server_events.token_style_resources.getGrinchTokenDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iconName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Equipment and Consumables, Events and Handlers

### grinch_progression.gui.server_events.token_style_resources.getGrinchTokenImage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (size, iconName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Equipment and Consumables, Events and Handlers

### grinch_progression.gui.server_events.token_style_resources.getGrinchTokenName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iconName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Equipment and Consumables, Events and Handlers

### grinch_progression.gui.server_events.token_style_resources.registerGrinchTokenStyleResources

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Equipment and Consumables, Events and Handlers

## Relationships

- grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources - **DECLARES_METHOD** -> grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources.getTitle (Runtime class dictionary)
- grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources - **DECLARES_METHOD** -> grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources.getImage (Runtime class dictionary)
- grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources - **DECLARES_METHOD** -> grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources.getDescription (Runtime class dictionary)
- grinch_progression.gui.server_events.token_style_resources - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch_progression.gui.server_events.token_style_resources - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch_progression.gui.server_events.token_style_resources - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch_progression.gui.server_events.token_style_resources - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)