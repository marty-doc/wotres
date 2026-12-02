# cgf_components.hover_group_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.hover_group_components
- **Objects:** 20
- **Updated:** 2026-12-02 10:57:54

## Objects

### cgf_components.hover_group_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/hover_group_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "HoverGroupSystem", 
    "HoverGroupTrackerComponent", 
    "HoverSoundComponent", 
    "HoverableComponent", 
    "IsHoveredComponent", 
    "SoundGroups", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.hover_group_components.ComponentProperty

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

### cgf_components.hover_group_components.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hover_group_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.hover_group_components.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_group_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.hover_group_components.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_group_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.hover_group_components.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.hover_group_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.hover_group_components.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.hover_group_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.hover_group_components.HoverGroupSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HoverGroupTrackerAccess", 
    "HoverSoundActivated", 
    "HoverSoundDeactivated", 
    "HoverableActivated", 
    "HoverableDeactivated", 
    "Reactions", 
    "onHoverAdded", 
    "onHoverRemoved", 
    "onHoverSoundAdded", 
    "onHoverSoundRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.hover_group_components.HoverGroupSystem.onHoverAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hoverableComponent, gameObject, hoverGroupTrackerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hover_group_components.HoverGroupSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.hover_group_components.HoverGroupSystem.onHoverRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hoverableComponent, gameObject, hoverGroupTrackerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hover_group_components.HoverGroupSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.hover_group_components.HoverGroupSystem.onHoverSoundAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hoverSound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hover_group_components.HoverGroupSystem"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.hover_group_components.HoverGroupSystem.onHoverSoundRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hoverSound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hover_group_components.HoverGroupSystem"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.hover_group_components.HoverGroupSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hover_group_components.HoverGroupSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.hover_group_components.HoverGroupTrackerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "addHoveredGO", 
    "domain", 
    "editorTitle", 
    "group", 
    "removeHoveredGO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.hover_group_components.HoverGroupTrackerComponent.addHoveredGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hover_group_components.HoverGroupTrackerComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.hover_group_components.HoverGroupTrackerComponent.removeHoveredGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hover_group_components.HoverGroupTrackerComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.hover_group_components.HoverSoundComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "hoverAddingSound", 
    "hoverRemovingSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### cgf_components.hover_group_components.HoverableComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "groupTracker"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.hover_group_components.IsHoveredComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.hover_group_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- cgf_components.hover_group_components.IsHoveredComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.hover_group_components.HoverGroupSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.hover_group_components.HoverGroupSystem - **DECLARES_METHOD** -> cgf_components.hover_group_components.HoverGroupSystem.onHoverRemoved (Runtime class dictionary)
- cgf_components.hover_group_components.HoverGroupSystem - **DECLARES_METHOD** -> cgf_components.hover_group_components.HoverGroupSystem.update (Runtime class dictionary)
- cgf_components.hover_group_components.HoverGroupSystem - **DECLARES_METHOD** -> cgf_components.hover_group_components.HoverGroupSystem.onHoverSoundRemoved (Runtime class dictionary)
- cgf_components.hover_group_components.HoverGroupSystem - **DECLARES_METHOD** -> cgf_components.hover_group_components.HoverGroupSystem.onHoverAdded (Runtime class dictionary)
- cgf_components.hover_group_components.HoverGroupSystem - **DECLARES_METHOD** -> cgf_components.hover_group_components.HoverGroupSystem.onHoverSoundAdded (Runtime class dictionary)
- cgf_components.hover_group_components.HoverableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.hover_group_components.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.hover_group_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.hover_group_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components.hover_group_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.hover_group_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components.hover_group_components.ComponentProperty - **DECLARES_METHOD** -> cgf_components.hover_group_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.hover_group_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.hover_group_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.hover_group_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.hover_group_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.hover_group_components.HoverGroupTrackerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.hover_group_components.HoverGroupTrackerComponent - **DECLARES_METHOD** -> cgf_components.hover_group_components.HoverGroupTrackerComponent.removeHoveredGO (Runtime class dictionary)
- cgf_components.hover_group_components.HoverGroupTrackerComponent - **DECLARES_METHOD** -> cgf_components.hover_group_components.HoverGroupTrackerComponent.addHoveredGO (Runtime class dictionary)
- cgf_components.hover_group_components - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.hover_group_components - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- cgf_components.hover_group_components.HoverSoundComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)