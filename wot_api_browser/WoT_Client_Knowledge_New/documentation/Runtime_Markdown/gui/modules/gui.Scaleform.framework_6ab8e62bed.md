# gui.Scaleform.framework

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework
- **Objects:** 13
- **Updated:** 2026-12-02 11:03:21

## Objects

### gui.Scaleform.framework

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "COMMON_VIEW_ALIAS", 
    "ComponentSettings", 
    "ContainerSettings", 
    "GroupedViewSettings", 
    "ScopeControllers", 
    "ScopeTemplates", 
    "UIFrameworkImpl", 
    "ViewSettings", 
    "WaitingView", 
    "WindowLayer", 
    "absolute_import", 
    "application", 
    "entities", 
    "getSwfExtensionUrl", 
    "gui", 
    "managers", 
    "namedtuple", 
    "package_layout", 
    "settings", 
    "tooltip_mgr", 
    "ui_logging_manager", 
    "view_events_listener", 
    "view_overrider"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.COMMON_VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BATTLE", 
    "CURSOR", 
    "LOBBY", 
    "LOGIN", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.ComponentSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.framework.ContainerSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.ContainerSettings"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.GroupedViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getDAAPIObject", 
    "replaceSettings", 
    "toImmutableSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.framework.GroupedViewSettings.getDAAPIObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.GroupedViewSettings"
}

### gui.Scaleform.framework.GroupedViewSettings.replaceSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.GroupedViewSettings"
}

### gui.Scaleform.framework.GroupedViewSettings.toImmutableSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.GroupedViewSettings"
}

### gui.Scaleform.framework.UIFrameworkImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "GUI_IMPL", 
    "SCALEFORM", 
    "UNDEFINED", 
    "WULF_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.framework.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.framework.getSwfExtensionUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extension, swf)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.Scaleform.framework - **IMPORTS** -> gui.Scaleform.framework.managers (Runtime module namespace reference)
- gui.Scaleform.framework - **IMPORTS** -> gui.Scaleform.framework.WaitingView (Runtime module namespace reference)
- gui.Scaleform.framework.ComponentSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.framework.COMMON_VIEW_ALIAS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework - **IMPORTS** -> gui.Scaleform.framework.view_events_listener (Runtime module namespace reference)
- gui.Scaleform.framework - **IMPORTS** -> gui.Scaleform.framework.application (Runtime module namespace reference)
- gui.Scaleform.framework - **IMPORTS** -> gui.Scaleform.framework.tooltip_mgr (Runtime module namespace reference)
- gui.Scaleform.framework - **IMPORTS** -> gui.Scaleform.framework.ui_logging_manager (Runtime module namespace reference)
- gui.Scaleform.framework - **IMPORTS** -> gui.Scaleform.framework.ScopeControllers (Runtime module namespace reference)
- gui.Scaleform.framework.GroupedViewSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.framework.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.framework.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- gui.Scaleform.framework.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.framework.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- gui.Scaleform.framework.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.framework.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- gui.Scaleform.framework - **IMPORTS** -> gui.Scaleform.framework.package_layout (Runtime module namespace reference)
- gui.Scaleform.framework - **IMPORTS** -> gui.Scaleform.framework.settings (Runtime module namespace reference)
- gui.Scaleform.framework.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework - **IMPORTS** -> gui (Runtime module namespace reference)
- gui.Scaleform.framework.UIFrameworkImpl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.ContainerSettings - **INHERITS** -> gui.Scaleform.framework.ContainerSettings (Runtime class __bases__)
- gui.Scaleform.framework - **IMPORTS** -> gui.Scaleform.framework.entities (Runtime module namespace reference)
- gui.Scaleform.framework - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.framework.ViewSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.framework - **IMPORTS** -> gui.Scaleform.framework.view_overrider (Runtime module namespace reference)