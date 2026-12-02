# web.web_client_api.request.graphics_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.request.graphics_settings
- **Objects:** 6
- **Updated:** 2026-12-02 11:23:43

## Objects

### web.web_client_api.request.graphics_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/request/graphics_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GraphicsSettingsWebApiMixin", 
    "LOG_DEBUG", 
    "W2CSchema", 
    "absolute_import", 
    "graphics", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Graphics and Rendering, Resources and Configuration

### web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "graphicsSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Graphics and Rendering, Resources and Configuration

### web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin.graphicsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Graphics and Rendering, Resources and Configuration

### web.web_client_api.request.graphics_settings.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Missions and Objectives, Graphics and Rendering

### web.web_client_api.request.graphics_settings.W2CSchema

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Graphics and Rendering, Resources and Configuration

### web.web_client_api.request.graphics_settings.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Graphics and Rendering, Resources and Configuration

## Relationships

- web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin.graphicsSettings (Runtime class dictionary)
- web.web_client_api.request.graphics_settings.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.request.graphics_settings - **IMPORTS** -> gui.shared.utils.graphics (Runtime module namespace reference)