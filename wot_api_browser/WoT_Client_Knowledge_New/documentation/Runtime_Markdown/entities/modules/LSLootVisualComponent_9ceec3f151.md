# LSLootVisualComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSLootVisualComponent
- **Objects:** 22
- **Updated:** 2026-12-02 10:56:57

## Objects

### LSLootVisualComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSLootVisualComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LSBuffSequencesComponent", 
    "LSLootVisualComponent", 
    "StrParam", 
    "absolute_import", 
    "groupComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSLootVisualComponent.LSBuffSequencesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_activateEffects", 
    "_animators", 
    "_checkNode", 
    "_componentConfigs", 
    "_createGameObject", 
    "_deactivateEffects", 
    "_hasAppearance", 
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "_onSniperModeChanged", 
    "_startEffects", 
    "_stopEffects", 
    "_triggerEffects", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSLootVisualComponent.LSBuffSequencesComponent._activateEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### LSLootVisualComponent.LSBuffSequencesComponent._animators

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### LSLootVisualComponent.LSBuffSequencesComponent._checkNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### LSLootVisualComponent.LSBuffSequencesComponent._componentConfigs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### LSLootVisualComponent.LSBuffSequencesComponent._createGameObject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSLootVisualComponent.LSBuffSequencesComponent._deactivateEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### LSLootVisualComponent.LSBuffSequencesComponent._hasAppearance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### LSLootVisualComponent.LSBuffSequencesComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### LSLootVisualComponent.LSBuffSequencesComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSLootVisualComponent.LSBuffSequencesComponent._onSniperModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### LSLootVisualComponent.LSBuffSequencesComponent._startEffects

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### LSLootVisualComponent.LSBuffSequencesComponent._stopEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### LSLootVisualComponent.LSBuffSequencesComponent._triggerEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### LSLootVisualComponent.LSBuffSequencesComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### LSLootVisualComponent.LSLootVisualComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onChangeLootState", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "set_lootState"
  ], 
  "bases": [
    "LSBuffSequencesComponent.LSBuffSequencesComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSLootVisualComponent.LSLootVisualComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSLootVisualComponent.LSLootVisualComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSLootVisualComponent.LSLootVisualComponent._onChangeLootState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSLootVisualComponent.LSLootVisualComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSLootVisualComponent.LSLootVisualComponent.set_lootState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSLootVisualComponent.LSLootVisualComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSLootVisualComponent.StrParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSLootVisualComponent.groupComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**specs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- LSLootVisualComponent.LSLootVisualComponent - **INHERITS** -> LSBuffSequencesComponent.LSBuffSequencesComponent (Runtime class __bases__)
- LSLootVisualComponent.LSLootVisualComponent - **DECLARES_METHOD** -> LSLootVisualComponent.LSLootVisualComponent._onAvatarReady (Runtime class dictionary)
- LSLootVisualComponent.LSLootVisualComponent - **DECLARES_METHOD** -> LSLootVisualComponent.LSLootVisualComponent._onChangeLootState (Runtime class dictionary)
- LSLootVisualComponent.LSLootVisualComponent - **DECLARES_METHOD** -> LSLootVisualComponent.LSLootVisualComponent.set_lootState (Runtime class dictionary)
- LSLootVisualComponent.StrParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- LSLootVisualComponent.LSBuffSequencesComponent - **INHERITS** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon (Runtime class __bases__)
- LSLootVisualComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSLootVisualComponent.LSBuffSequencesComponent._triggerEffects (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent - **DECLARES_PROPERTY** -> LSLootVisualComponent.LSBuffSequencesComponent._componentConfigs (Runtime property descriptor)
- LSLootVisualComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSLootVisualComponent.LSBuffSequencesComponent._activateEffects (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSLootVisualComponent.LSBuffSequencesComponent._startEffects (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSLootVisualComponent.LSBuffSequencesComponent._createGameObject (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent - **DECLARES_PROPERTY** -> LSLootVisualComponent.LSBuffSequencesComponent._animators (Runtime property descriptor)
- LSLootVisualComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSLootVisualComponent.LSBuffSequencesComponent._onAvatarReady (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSLootVisualComponent.LSBuffSequencesComponent._onAppearanceReady (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSLootVisualComponent.LSBuffSequencesComponent._onSniperModeChanged (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSLootVisualComponent.LSBuffSequencesComponent._checkNode (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSLootVisualComponent.LSBuffSequencesComponent.onDestroy (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSLootVisualComponent.LSBuffSequencesComponent._stopEffects (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent - **DECLARES_PROPERTY** -> LSLootVisualComponent.LSBuffSequencesComponent._hasAppearance (Runtime property descriptor)
- LSLootVisualComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSLootVisualComponent.LSBuffSequencesComponent._deactivateEffects (Runtime class dictionary)