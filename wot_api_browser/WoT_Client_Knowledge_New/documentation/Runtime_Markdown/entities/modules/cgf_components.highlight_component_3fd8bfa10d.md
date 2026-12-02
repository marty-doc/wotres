# cgf_components.highlight_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.highlight_component
- **Objects:** 32
- **Updated:** 2026-12-02 10:57:54

## Objects

### cgf_components.highlight_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/highlight_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "DynamicModelComponent", 
    "HighlightComponent", 
    "HighlightSystem", 
    "IsHighlighted", 
    "IsHoveredComponent", 
    "SelectionComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.highlight_component.ComponentProperty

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

### cgf_components.highlight_component.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.highlight_component.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.highlight_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.highlight_component.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.highlight_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.highlight_component.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.highlight_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.highlight_component.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.highlight_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.highlight_component.DynamicModelComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "attachToCompound", 
    "detachFromCompound", 
    "getModelName", 
    "getRootSuperModel", 
    "setMaterialDiffuseMap", 
    "setMaterialParameterFloat", 
    "setMaterialParameterVector2", 
    "setMaterialParameterVector3", 
    "setMaterialParameterVector4", 
    "setOverlayEnabled"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### cgf_components.highlight_component.DynamicModelComponent.attachToCompound

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

attachToCompound(self: GenericComponents.DynamicModelComponent, arg0: BigWorld.PyAttachment) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables, User Interface

### cgf_components.highlight_component.DynamicModelComponent.detachFromCompound

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

detachFromCompound(self: GenericComponents.DynamicModelComponent, arg0: BigWorld.PyAttachment) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables, User Interface

### cgf_components.highlight_component.DynamicModelComponent.getModelName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getModelName(self: GenericComponents.DynamicModelComponent) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.highlight_component.DynamicModelComponent.getRootSuperModel

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getRootSuperModel(self: GenericComponents.DynamicModelComponent) ->

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### cgf_components.highlight_component.DynamicModelComponent.setMaterialDiffuseMap

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMaterialDiffuseMap(self: GenericComponents.DynamicModelComponent, arg0: unicode) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.highlight_component.DynamicModelComponent.setMaterialParameterFloat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMaterialParameterFloat(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: float) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.highlight_component.DynamicModelComponent.setMaterialParameterVector2

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMaterialParameterVector2(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.highlight_component.DynamicModelComponent.setMaterialParameterVector3

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMaterialParameterVector3(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.highlight_component.DynamicModelComponent.setMaterialParameterVector4

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMaterialParameterVector4(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector4) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.highlight_component.DynamicModelComponent.setOverlayEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setOverlayEnabled(self: GenericComponents.DynamicModelComponent, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### cgf_components.highlight_component.HighlightComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "color", 
    "colorIndex", 
    "domain", 
    "drawerMode", 
    "editorTitle", 
    "group", 
    "groupName", 
    "overridenHighlightModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.highlight_component.HighlightSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "DynamicModelAccess", 
    "DynamicModelHighlightActivated", 
    "DynamicModelHighlightDeactivated", 
    "HighlightComponentDeactivated", 
    "HighlightModelIterate", 
    "HoverActivated", 
    "HoverDeactivated", 
    "Reactions", 
    "_HighlightSystem__edgeDetectDynamicModel", 
    "_HighlightSystem__enableGroupDraw", 
    "onDynamicModelHighlightAdded", 
    "onDynamicModelHighlightRemoved", 
    "onHighlightComponentRemoved", 
    "onHoverAdded", 
    "onHoverRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.highlight_component.HighlightSystem._HighlightSystem__edgeDetectDynamicModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, highlightComponent, dynamicModelComponent, dynamicModelAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.HighlightSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Detection and Visibility, Equipment and Consumables, User Interface

### cgf_components.highlight_component.HighlightSystem._HighlightSystem__enableGroupDraw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, groupName, highlightModelIterate, dynamicModelAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.HighlightSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.highlight_component.HighlightSystem.onDynamicModelHighlightAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, highlightComponent, dynamicModelComponent, dynamicModelAccess, highlightModelIterate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.HighlightSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.highlight_component.HighlightSystem.onDynamicModelHighlightRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, highlightComponent, dynamicModelComponent, dynamicModelAccess, highlightModelIterate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.HighlightSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.highlight_component.HighlightSystem.onHighlightComponentRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, highlightComponent, dynamicModelComponent, dynamicModelAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.HighlightSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.highlight_component.HighlightSystem.onHoverAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selection, gameObject, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.HighlightSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.highlight_component.HighlightSystem.onHoverRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selection, gameObject, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.HighlightSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.highlight_component.HighlightSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.highlight_component.HighlightSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.highlight_component.IsHighlighted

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

### cgf_components.highlight_component.IsHoveredComponent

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

### cgf_components.highlight_component.SelectionComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "highlight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.highlight_component.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- cgf_components.highlight_component.IsHoveredComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.highlight_component.DynamicModelComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.highlight_component.DynamicModelComponent - **DECLARES_METHOD** -> cgf_components.highlight_component.DynamicModelComponent.setMaterialParameterVector2 (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent - **DECLARES_METHOD** -> cgf_components.highlight_component.DynamicModelComponent.setMaterialParameterVector3 (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent - **DECLARES_METHOD** -> cgf_components.highlight_component.DynamicModelComponent.setMaterialParameterVector4 (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent - **DECLARES_METHOD** -> cgf_components.highlight_component.DynamicModelComponent.attachToCompound (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent - **DECLARES_METHOD** -> cgf_components.highlight_component.DynamicModelComponent.setOverlayEnabled (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent - **DECLARES_METHOD** -> cgf_components.highlight_component.DynamicModelComponent.setMaterialParameterFloat (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent - **DECLARES_METHOD** -> cgf_components.highlight_component.DynamicModelComponent.getRootSuperModel (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent - **DECLARES_METHOD** -> cgf_components.highlight_component.DynamicModelComponent.getModelName (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent - **DECLARES_METHOD** -> cgf_components.highlight_component.DynamicModelComponent.detachFromCompound (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent - **DECLARES_METHOD** -> cgf_components.highlight_component.DynamicModelComponent.setMaterialDiffuseMap (Runtime class dictionary)
- cgf_components.highlight_component.IsHighlighted - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.highlight_component.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.highlight_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.highlight_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.highlight_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.highlight_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.highlight_component.ComponentProperty - **DECLARES_METHOD** -> cgf_components.highlight_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.highlight_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.highlight_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.highlight_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.highlight_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.highlight_component - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.highlight_component.HighlightComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.highlight_component.HighlightSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.highlight_component.HighlightSystem - **DECLARES_METHOD** -> cgf_components.highlight_component.HighlightSystem.update (Runtime class dictionary)
- cgf_components.highlight_component.HighlightSystem - **DECLARES_METHOD** -> cgf_components.highlight_component.HighlightSystem._HighlightSystem__edgeDetectDynamicModel (Runtime class dictionary)
- cgf_components.highlight_component.HighlightSystem - **DECLARES_METHOD** -> cgf_components.highlight_component.HighlightSystem.onHighlightComponentRemoved (Runtime class dictionary)
- cgf_components.highlight_component.HighlightSystem - **DECLARES_METHOD** -> cgf_components.highlight_component.HighlightSystem.onDynamicModelHighlightRemoved (Runtime class dictionary)
- cgf_components.highlight_component.HighlightSystem - **DECLARES_METHOD** -> cgf_components.highlight_component.HighlightSystem.onHoverRemoved (Runtime class dictionary)
- cgf_components.highlight_component.HighlightSystem - **DECLARES_METHOD** -> cgf_components.highlight_component.HighlightSystem._HighlightSystem__enableGroupDraw (Runtime class dictionary)
- cgf_components.highlight_component.HighlightSystem - **DECLARES_METHOD** -> cgf_components.highlight_component.HighlightSystem.onDynamicModelHighlightAdded (Runtime class dictionary)
- cgf_components.highlight_component.HighlightSystem - **DECLARES_METHOD** -> cgf_components.highlight_component.HighlightSystem.onHoverAdded (Runtime class dictionary)
- cgf_components.highlight_component.SelectionComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.highlight_component - **IMPORTS** -> BigWorld (Runtime module namespace reference)