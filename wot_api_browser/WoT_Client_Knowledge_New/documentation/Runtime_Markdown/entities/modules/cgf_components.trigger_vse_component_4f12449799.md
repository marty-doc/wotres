# cgf_components.trigger_vse_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.trigger_vse_component
- **Objects:** 19
- **Updated:** 2026-12-02 10:57:55

## Objects

### cgf_components.trigger_vse_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/trigger_vse_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "Event", 
    "TriggerVSEComponent", 
    "TriggerVisualScriptComponentsSystem", 
    "VSEComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.trigger_vse_component.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.trigger_vse_component.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.trigger_vse_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.trigger_vse_component.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.trigger_vse_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.trigger_vse_component.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.trigger_vse_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.trigger_vse_component.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.trigger_vse_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.trigger_vse_component.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.trigger_vse_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.trigger_vse_component.TriggerVSEComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "eventName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.trigger_vse_component.TriggerVisualScriptComponentsSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "Reactions", 
    "TriggerActivated", 
    "TriggerDeactivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.trigger_vse_component.TriggerVisualScriptComponentsSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.trigger_vse_component.TriggerVisualScriptComponentsSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.trigger_vse_component.VSEComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "context", 
    "setInputParameter", 
    "setOptionalInputParam", 
    "setVariables", 
    "start", 
    "stop", 
    "triggerEvent"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.trigger_vse_component.VSEComponent.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.trigger_vse_component.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.trigger_vse_component.VSEComponent.setInputParameter

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setInputParameter(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.trigger_vse_component.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Localization and Text

### cgf_components.trigger_vse_component.VSEComponent.setOptionalInputParam

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setOptionalInputParam(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.trigger_vse_component.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Localization and Text

### cgf_components.trigger_vse_component.VSEComponent.setVariables

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVariables(self: GenericComponents.VSEComponent, arg0: BW::ScriptDict) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.trigger_vse_component.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.trigger_vse_component.VSEComponent.start

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

start(self: GenericComponents.VSEComponent) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.trigger_vse_component.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.trigger_vse_component.VSEComponent.stop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stop(self: GenericComponents.VSEComponent) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.trigger_vse_component.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.trigger_vse_component.VSEComponent.triggerEvent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

triggerEvent(self: GenericComponents.VSEComponent, arg0: unicode) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.trigger_vse_component.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### cgf_components.trigger_vse_component.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- cgf_components.trigger_vse_component.VSEComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.trigger_vse_component.VSEComponent - **DECLARES_METHOD** -> cgf_components.trigger_vse_component.VSEComponent.start (Runtime class dictionary)
- cgf_components.trigger_vse_component.VSEComponent - **DECLARES_METHOD** -> cgf_components.trigger_vse_component.VSEComponent.triggerEvent (Runtime class dictionary)
- cgf_components.trigger_vse_component.VSEComponent - **DECLARES_PROPERTY** -> cgf_components.trigger_vse_component.VSEComponent.context (Runtime property descriptor)
- cgf_components.trigger_vse_component.VSEComponent - **DECLARES_METHOD** -> cgf_components.trigger_vse_component.VSEComponent.setInputParameter (Runtime class dictionary)
- cgf_components.trigger_vse_component.VSEComponent - **DECLARES_METHOD** -> cgf_components.trigger_vse_component.VSEComponent.setOptionalInputParam (Runtime class dictionary)
- cgf_components.trigger_vse_component.VSEComponent - **DECLARES_METHOD** -> cgf_components.trigger_vse_component.VSEComponent.stop (Runtime class dictionary)
- cgf_components.trigger_vse_component.VSEComponent - **DECLARES_METHOD** -> cgf_components.trigger_vse_component.VSEComponent.setVariables (Runtime class dictionary)
- cgf_components.trigger_vse_component.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.trigger_vse_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.trigger_vse_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.trigger_vse_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.trigger_vse_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.trigger_vse_component.ComponentProperty - **DECLARES_METHOD** -> cgf_components.trigger_vse_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.trigger_vse_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.trigger_vse_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.trigger_vse_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.trigger_vse_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.trigger_vse_component.TriggerVisualScriptComponentsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.trigger_vse_component.TriggerVisualScriptComponentsSystem - **DECLARES_METHOD** -> cgf_components.trigger_vse_component.TriggerVisualScriptComponentsSystem.update (Runtime class dictionary)
- cgf_components.trigger_vse_component.TriggerVSEComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.trigger_vse_component - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.trigger_vse_component - **IMPORTS** -> Event (Runtime module namespace reference)