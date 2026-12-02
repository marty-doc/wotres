# cgf_components.shot_color_transmission_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.shot_color_transmission_component
- **Objects:** 9
- **Updated:** 2026-12-02 10:57:55

## Objects

### cgf_components.shot_color_transmission_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/shot_color_transmission_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "ShotColorTransmissionComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### cgf_components.shot_color_transmission_component.ComponentProperty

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### cgf_components.shot_color_transmission_component.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.shot_color_transmission_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### cgf_components.shot_color_transmission_component.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.shot_color_transmission_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### cgf_components.shot_color_transmission_component.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.shot_color_transmission_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### cgf_components.shot_color_transmission_component.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.shot_color_transmission_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### cgf_components.shot_color_transmission_component.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.shot_color_transmission_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### cgf_components.shot_color_transmission_component.ShotColorTransmissionComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "endValue", 
    "materialParam", 
    "startValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### cgf_components.shot_color_transmission_component.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- cgf_components.shot_color_transmission_component.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.shot_color_transmission_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.shot_color_transmission_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.shot_color_transmission_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.shot_color_transmission_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.shot_color_transmission_component.ComponentProperty - **DECLARES_METHOD** -> cgf_components.shot_color_transmission_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.shot_color_transmission_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.shot_color_transmission_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.shot_color_transmission_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.shot_color_transmission_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.shot_color_transmission_component.ShotColorTransmissionComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.shot_color_transmission_component - **IMPORTS** -> CGF (Runtime module namespace reference)