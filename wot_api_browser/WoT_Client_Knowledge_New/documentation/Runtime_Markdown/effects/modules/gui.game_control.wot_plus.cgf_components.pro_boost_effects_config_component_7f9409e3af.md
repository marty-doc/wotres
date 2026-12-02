# gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component
- **Objects:** 9
- **Updated:** 2026-12-02 11:05:35

## Objects

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effects_config_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "ProBoostEffectsConfigComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty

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

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ProBoostEffectsConfigComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "activationPrefab", 
    "category", 
    "deactivationPrefab", 
    "domain", 
    "editorTitle", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

## Relationships

- gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ProBoostEffectsConfigComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.index (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.name (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.applyIndex (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.ownerName (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.metadata (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component - **IMPORTS** -> CGF (Runtime module namespace reference)