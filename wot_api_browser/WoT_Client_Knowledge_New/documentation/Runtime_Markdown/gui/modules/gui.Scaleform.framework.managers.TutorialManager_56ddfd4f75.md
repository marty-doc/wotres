# gui.Scaleform.framework.managers.TutorialManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.managers.TutorialManager
- **Objects:** 32
- **Updated:** 2026-12-02 11:03:28

## Objects

### gui.Scaleform.framework.managers.TutorialManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/managers/TutorialManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Event", 
    "EventManager", 
    "ScaleformTutorialManager", 
    "TutorialManagerMeta", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.TutorialManager.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.managers.TutorialManager.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.managers.TutorialManager.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.managers.TutorialManager.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.managers.TutorialManager.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.Scaleform.framework.managers.TutorialManager.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_dispose", 
    "onComponentDisposed", 
    "onComponentFound", 
    "onEffectCompleted", 
    "onTriggerActivated"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.TutorialManagerMeta.TutorialManagerMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager.onComponentDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager"
}

### gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager.onComponentFound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, viewTutorialId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager"
}

### gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager.onEffectCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, effectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager.onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, triggerId, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "as_disposeExternalComponentS", 
    "as_externalComponentFoundS", 
    "as_getComponentGlobalBoundsS", 
    "as_getComponentPathS", 
    "as_hideEffectS", 
    "as_setComponentViewCriteriaS", 
    "as_setConditionsS", 
    "as_setCriteriaS", 
    "as_setDescriptionsS", 
    "as_setSystemEnabledS", 
    "as_setTriggersS", 
    "as_showEffectS", 
    "as_updateExternalComponentS", 
    "onComponentDisposed", 
    "onComponentFound", 
    "onEffectCompleted", 
    "onTriggerActivated", 
    "onUbTrackedVarChanged"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_disposeExternalComponentS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, viewTutorialId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_externalComponentFoundS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, viewTutorialId, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_getComponentGlobalBoundsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewTutorialId, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_getComponentPathS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewTutorialId, botNetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_hideEffectS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewTutorialId, componentId, effType, builder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setComponentViewCriteriaS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, viewTutorialId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setConditionsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setCriteriaS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteriaName, criteriaValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setDescriptionsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setSystemEnabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setTriggersS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, triggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_showEffectS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewTutorialId, componentId, effType, builderData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_updateExternalComponentS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, viewTutorialId, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onComponentDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onComponentFound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, viewTutorialId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onEffectCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, effectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, triggerId, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onUbTrackedVarChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewTutorialId, botNetID, varName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

## Relationships

- gui.Scaleform.framework.managers.TutorialManager.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.TutorialManager.EventManager - **DECLARES_PROPERTY** -> gui.Scaleform.framework.managers.TutorialManager.EventManager.hasAnyListener (Runtime property descriptor)
- gui.Scaleform.framework.managers.TutorialManager.EventManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.EventManager.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.EventManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.EventManager.register (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setCriteriaS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onUbTrackedVarChanged (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_disposeExternalComponentS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setSystemEnabledS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_hideEffectS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onEffectCompleted (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setTriggersS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_showEffectS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onComponentDisposed (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setDescriptionsS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setComponentViewCriteriaS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_getComponentGlobalBoundsS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onTriggerActivated (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_externalComponentFoundS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_updateExternalComponentS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.onComponentFound (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_getComponentPathS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.TutorialManagerMeta.as_setConditionsS (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.TutorialManagerMeta.TutorialManagerMeta (Runtime class __bases__)
- gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager.onEffectCompleted (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager.onComponentFound (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager.onComponentDisposed (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager.onTriggerActivated (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.ScaleformTutorialManager._dispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.TutorialManager.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.Scaleform.framework.managers.TutorialManager.Event - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.TutorialManager.Event.clear (Runtime class dictionary)