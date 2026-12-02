# notification.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/notification.utils
- **Objects:** 18
- **Updated:** 2026-12-02 11:22:08

## Objects

### notification.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/notification/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GFNotificationInject", 
    "IGuiLoader", 
    "WindowLayer", 
    "absolute_import", 
    "dependency", 
    "dynamicNotificationRegister", 
    "events", 
    "g_eventBus", 
    "typing"
  ]
}

**Additional Topics:** Social Features and Communication

### notification.utils.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.utils.GFNotificationInject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_makeInjectView"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

**Additional Topics:** Social Features and Communication

### notification.utils.GFNotificationInject._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.utils.GFNotificationInject"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.utils.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Social Features and Communication

### notification.utils.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Social Features and Communication

### notification.utils.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Social Features and Communication

### notification.utils.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Social Features and Communication

### notification.utils.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Social Features and Communication

### notification.utils.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Social Features and Communication

### notification.utils.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Resources and Configuration, Social Features and Communication

### notification.utils.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Social Features and Communication

### notification.utils.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Localization and Text, Platform and System Integration, Social Features and Communication

### notification.utils.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Social Features and Communication

### notification.utils.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Logging and Diagnostics, Social Features and Communication

### notification.utils.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Social Features and Communication

### notification.utils.WindowLayer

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

**Additional Topics:** User Interface, Social Features and Communication

### notification.utils.dynamicNotificationRegister

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, component, alias, gfViewName, isPopUp, linkageData, onDone)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- notification.utils - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- notification.utils.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.utils.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.utils.IGuiLoader - **DECLARES_PROPERTY** -> notification.utils.IGuiLoader.entitiesFactory (Runtime property descriptor)
- notification.utils.IGuiLoader - **DECLARES_PROPERTY** -> notification.utils.IGuiLoader.scale (Runtime property descriptor)
- notification.utils.IGuiLoader - **DECLARES_PROPERTY** -> notification.utils.IGuiLoader.resourceManager (Runtime property descriptor)
- notification.utils.IGuiLoader - **DECLARES_PROPERTY** -> notification.utils.IGuiLoader.uiLogger (Runtime property descriptor)
- notification.utils.IGuiLoader - **DECLARES_PROPERTY** -> notification.utils.IGuiLoader.formatters (Runtime property descriptor)
- notification.utils.IGuiLoader - **DECLARES_METHOD** -> notification.utils.IGuiLoader.fini (Runtime class dictionary)
- notification.utils.IGuiLoader - **DECLARES_METHOD** -> notification.utils.IGuiLoader.init (Runtime class dictionary)
- notification.utils.IGuiLoader - **DECLARES_PROPERTY** -> notification.utils.IGuiLoader.layoutManager (Runtime property descriptor)
- notification.utils.IGuiLoader - **DECLARES_PROPERTY** -> notification.utils.IGuiLoader.windowsManager (Runtime property descriptor)
- notification.utils.IGuiLoader - **DECLARES_PROPERTY** -> notification.utils.IGuiLoader.systemLocale (Runtime property descriptor)
- notification.utils.IGuiLoader - **DECLARES_PROPERTY** -> notification.utils.IGuiLoader.tutorial (Runtime property descriptor)
- notification.utils.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.utils - **IMPORTS** -> typing (Runtime module namespace reference)
- notification.utils.GFNotificationInject - **INHERITS** -> gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- notification.utils.GFNotificationInject - **DECLARES_METHOD** -> notification.utils.GFNotificationInject._makeInjectView (Runtime class dictionary)
- notification.utils - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)