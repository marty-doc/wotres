# battleground.components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battleground.components
- **Objects:** 87
- **Updated:** 2026-12-02 10:57:50

## Objects

### battleground.components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/battleground/components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AnimationSequence", 
    "AvatarRelatedComponent", 
    "BattlegroundSequenceSystem", 
    "BigWorld", 
    "CGF", 
    "ClientArenaComponent", 
    "Component", 
    "ComponentController", 
    "ComponentDescriptorTyped", 
    "ComponentProperty", 
    "CompoundSequenceObject", 
    "EffectPlayer", 
    "EffectPlayerObject", 
    "EffectsList", 
    "ISelfAssembler", 
    "Math", 
    "ModelComponent", 
    "SequenceComponent", 
    "SequenceObject", 
    "SmartSequenceObject", 
    "TerrainAreaComponent", 
    "TerrainAreaObject", 
    "_SequenceAnimatorTimer", 
    "absolute_import", 
    "g_playerEvents", 
    "isPlayerAvatar", 
    "math_utils", 
    "registerComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.AvatarRelatedComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "activate", 
    "deactivate"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.AvatarRelatedComponent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.AvatarRelatedComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.AvatarRelatedComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.AvatarRelatedComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.AvatarRelatedComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.AvatarRelatedComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.BattlegroundSequenceSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Deactivate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### battleground.components.BattlegroundSequenceSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.BattlegroundSequenceSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### battleground.components.ClientArenaComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addSyncDataCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ClientArenaComponent.addSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### battleground.components.ClientArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### battleground.components.ClientArenaComponent.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ClientArenaComponent.removeSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### battleground.components.ClientArenaComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.Component

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.Component.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.Component"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.Component.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.Component"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.Component.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.Component"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ComponentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "activate", 
    "addComponent", 
    "deactivate", 
    "destroy", 
    "registerComponent", 
    "removeComponent", 
    "reset", 
    "touchDescriptor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ComponentController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ComponentController.addComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ComponentController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ComponentController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ComponentController"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, User Interface

### battleground.components.ComponentController.registerComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ComponentController.removeComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ComponentController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ComponentController.touchDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptorName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### battleground.components.ComponentDescriptorTyped

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "components_base.component_descriptor.ComponentDescriptor"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### battleground.components.ComponentProperty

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battleground.components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battleground.components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.CompoundSequenceObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "bindAndStart"
  ], 
  "bases": [
    "battleground.components.SequenceObject"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.CompoundSequenceObject.bindAndStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.CompoundSequenceObject"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.EffectPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "play", 
    "stop"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.EffectPlayer.play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pickupPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.EffectPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.EffectPlayer.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.EffectPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.EffectPlayerObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "effectList", 
    "start", 
    "stop"
  ], 
  "bases": [
    "components_base.component_controller.ComponentController"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.EffectPlayerObject.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.EffectPlayerObject"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.EffectPlayerObject.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.EffectPlayerObject"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ISelfAssembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "assembleOnLoad"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ISelfAssembler.assembleOnLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ISelfAssembler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ModelComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "activate", 
    "attach", 
    "compoundModel", 
    "deactivate", 
    "detach", 
    "position", 
    "setMotor", 
    "setPosition"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ModelComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ModelComponent.attach

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ModelComponent.compoundModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.components.ModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ModelComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ModelComponent.detach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attachment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ModelComponent.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.components.ModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ModelComponent.setMotor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.ModelComponent.setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.ModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_SequenceComponent__startUnchecked", 
    "_SequenceComponent__stopUnchecked", 
    "bindAsTerrainEffect", 
    "bindToCompound", 
    "bindToModel", 
    "createTerrainEffect", 
    "deactivate", 
    "destroy", 
    "disable", 
    "enable", 
    "sequenceAnimator", 
    "setTrigger", 
    "start", 
    "stop", 
    "unbind"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceComponent._SequenceComponent__startUnchecked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceComponent._SequenceComponent__stopUnchecked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceComponent.bindAsTerrainEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceComponent.bindToCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceComponent.bindToModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, spaceId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceComponent.createTerrainEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceComponent.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceComponent.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceComponent.sequenceAnimator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.components.SequenceComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceComponent.setTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceComponent.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceComponent.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceComponent.unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "bindAndStart", 
    "enable", 
    "sequence", 
    "start", 
    "stop", 
    "unbind"
  ], 
  "bases": [
    "components_base.component_controller.ComponentController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceObject.bindAndStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceObject"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceObject.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceObject"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceObject.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceObject"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceObject.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceObject"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SequenceObject.unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SequenceObject"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SmartSequenceObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "bindAndStart"
  ], 
  "bases": [
    "battleground.components.SequenceObject"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.SmartSequenceObject.bindAndStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.SmartSequenceObject"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.TerrainAreaComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### battleground.components.TerrainAreaObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "assembleOnLoad", 
    "model", 
    "setMotor", 
    "setPosition", 
    "terrainArea"
  ], 
  "bases": [
    "components_base.component_controller.ComponentController", 
    "battleground.iself_assembler.ISelfAssembler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### battleground.components.TerrainAreaObject.assembleOnLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.TerrainAreaObject"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### battleground.components.TerrainAreaObject.setMotor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.TerrainAreaObject"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### battleground.components.TerrainAreaObject.setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components.TerrainAreaObject"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### battleground.components._SequenceAnimatorTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "destroy", 
    "domain", 
    "parent", 
    "tick", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### battleground.components._SequenceAnimatorTimer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components._SequenceAnimatorTimer"
}

**Additional Topics:** Animation, Damage and Destruction, Entities and Components, Equipment and Consumables

### battleground.components._SequenceAnimatorTimer.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.components._SequenceAnimatorTimer"
}

**Additional Topics:** Timers and Scheduling, Animation, Entities and Components, Equipment and Consumables

### battleground.components.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battleground.components.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- battleground.components.ComponentController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.components.ComponentController - **DECLARES_METHOD** -> battleground.components.ComponentController.reset (Runtime class dictionary)
- battleground.components.ComponentController - **DECLARES_METHOD** -> battleground.components.ComponentController.activate (Runtime class dictionary)
- battleground.components.ComponentController - **DECLARES_METHOD** -> battleground.components.ComponentController.addComponent (Runtime class dictionary)
- battleground.components.ComponentController - **DECLARES_METHOD** -> battleground.components.ComponentController.deactivate (Runtime class dictionary)
- battleground.components.ComponentController - **DECLARES_METHOD** -> battleground.components.ComponentController.registerComponent (Runtime class dictionary)
- battleground.components.ComponentController - **DECLARES_METHOD** -> battleground.components.ComponentController.removeComponent (Runtime class dictionary)
- battleground.components.ComponentController - **DECLARES_METHOD** -> battleground.components.ComponentController.destroy (Runtime class dictionary)
- battleground.components.ComponentController - **DECLARES_METHOD** -> battleground.components.ComponentController.touchDescriptor (Runtime class dictionary)
- battleground.components.BattlegroundSequenceSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- battleground.components.BattlegroundSequenceSystem - **DECLARES_METHOD** -> battleground.components.BattlegroundSequenceSystem.update (Runtime class dictionary)
- battleground.components - **IMPORTS** -> helpers.EffectsList (Runtime module namespace reference)
- battleground.components - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- battleground.components - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- battleground.components - **IMPORTS** -> CGF (Runtime module namespace reference)
- battleground.components - **IMPORTS** -> Math (Runtime module namespace reference)
- battleground.components.EffectPlayerObject - **INHERITS** -> components_base.component_controller.ComponentController (Runtime class __bases__)
- battleground.components.EffectPlayerObject - **DECLARES_METHOD** -> battleground.components.EffectPlayerObject.start (Runtime class dictionary)
- battleground.components.EffectPlayerObject - **DECLARES_METHOD** -> battleground.components.EffectPlayerObject.stop (Runtime class dictionary)
- battleground.components._SequenceAnimatorTimer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.components._SequenceAnimatorTimer - **DECLARES_METHOD** -> battleground.components._SequenceAnimatorTimer.destroy (Runtime class dictionary)
- battleground.components._SequenceAnimatorTimer - **DECLARES_METHOD** -> battleground.components._SequenceAnimatorTimer.tick (Runtime class dictionary)
- battleground.components.CompoundSequenceObject - **INHERITS** -> battleground.components.SequenceObject (Runtime class __bases__)
- battleground.components.CompoundSequenceObject - **DECLARES_METHOD** -> battleground.components.CompoundSequenceObject.bindAndStart (Runtime class dictionary)
- battleground.components.SequenceObject - **INHERITS** -> components_base.component_controller.ComponentController (Runtime class __bases__)
- battleground.components.SequenceObject - **DECLARES_METHOD** -> battleground.components.SequenceObject.enable (Runtime class dictionary)
- battleground.components.SequenceObject - **DECLARES_METHOD** -> battleground.components.SequenceObject.bindAndStart (Runtime class dictionary)
- battleground.components.SequenceObject - **DECLARES_METHOD** -> battleground.components.SequenceObject.stop (Runtime class dictionary)
- battleground.components.SequenceObject - **DECLARES_METHOD** -> battleground.components.SequenceObject.unbind (Runtime class dictionary)
- battleground.components.SequenceObject - **DECLARES_METHOD** -> battleground.components.SequenceObject.start (Runtime class dictionary)
- battleground.components.TerrainAreaComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- battleground.components.SmartSequenceObject - **INHERITS** -> battleground.components.SequenceObject (Runtime class __bases__)
- battleground.components.SmartSequenceObject - **DECLARES_METHOD** -> battleground.components.SmartSequenceObject.bindAndStart (Runtime class dictionary)
- battleground.components.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.components.ComponentProperty - **DECLARES_PROPERTY** -> battleground.components.ComponentProperty.index (Runtime property descriptor)
- battleground.components.ComponentProperty - **DECLARES_PROPERTY** -> battleground.components.ComponentProperty.name (Runtime property descriptor)
- battleground.components.ComponentProperty - **DECLARES_METHOD** -> battleground.components.ComponentProperty.applyIndex (Runtime class dictionary)
- battleground.components.ComponentProperty - **DECLARES_PROPERTY** -> battleground.components.ComponentProperty.ownerName (Runtime property descriptor)
- battleground.components.ComponentProperty - **DECLARES_PROPERTY** -> battleground.components.ComponentProperty.metadata (Runtime property descriptor)
- battleground.components.Component - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.components.Component - **DECLARES_METHOD** -> battleground.components.Component.activate (Runtime class dictionary)
- battleground.components.Component - **DECLARES_METHOD** -> battleground.components.Component.deactivate (Runtime class dictionary)
- battleground.components.Component - **DECLARES_METHOD** -> battleground.components.Component.destroy (Runtime class dictionary)
- battleground.components.ISelfAssembler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.components.ISelfAssembler - **DECLARES_METHOD** -> battleground.components.ISelfAssembler.assembleOnLoad (Runtime class dictionary)
- battleground.components - **IMPORTS** -> math_utils (Runtime module namespace reference)
- battleground.components.ComponentDescriptorTyped - **INHERITS** -> components_base.component_descriptor.ComponentDescriptor (Runtime class __bases__)
- battleground.components.TerrainAreaObject - **INHERITS** -> components_base.component_controller.ComponentController (Runtime class __bases__)
- battleground.components.TerrainAreaObject - **INHERITS** -> battleground.iself_assembler.ISelfAssembler (Runtime class __bases__)
- battleground.components.TerrainAreaObject - **DECLARES_METHOD** -> battleground.components.TerrainAreaObject.assembleOnLoad (Runtime class dictionary)
- battleground.components.TerrainAreaObject - **DECLARES_METHOD** -> battleground.components.TerrainAreaObject.setPosition (Runtime class dictionary)
- battleground.components.TerrainAreaObject - **DECLARES_METHOD** -> battleground.components.TerrainAreaObject.setMotor (Runtime class dictionary)
- battleground.components.ModelComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- battleground.components.ModelComponent - **DECLARES_METHOD** -> battleground.components.ModelComponent.activate (Runtime class dictionary)
- battleground.components.ModelComponent - **DECLARES_METHOD** -> battleground.components.ModelComponent.deactivate (Runtime class dictionary)
- battleground.components.ModelComponent - **DECLARES_PROPERTY** -> battleground.components.ModelComponent.compoundModel (Runtime property descriptor)
- battleground.components.ModelComponent - **DECLARES_METHOD** -> battleground.components.ModelComponent.attach (Runtime class dictionary)
- battleground.components.ModelComponent - **DECLARES_PROPERTY** -> battleground.components.ModelComponent.position (Runtime property descriptor)
- battleground.components.ModelComponent - **DECLARES_METHOD** -> battleground.components.ModelComponent.setPosition (Runtime class dictionary)
- battleground.components.ModelComponent - **DECLARES_METHOD** -> battleground.components.ModelComponent.setMotor (Runtime class dictionary)
- battleground.components.ModelComponent - **DECLARES_METHOD** -> battleground.components.ModelComponent.detach (Runtime class dictionary)
- battleground.components.EffectPlayer - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- battleground.components.EffectPlayer - **DECLARES_METHOD** -> battleground.components.EffectPlayer.play (Runtime class dictionary)
- battleground.components.EffectPlayer - **DECLARES_METHOD** -> battleground.components.EffectPlayer.stop (Runtime class dictionary)
- battleground.components.SequenceComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- battleground.components.SequenceComponent - **DECLARES_METHOD** -> battleground.components.SequenceComponent._SequenceComponent__stopUnchecked (Runtime class dictionary)
- battleground.components.SequenceComponent - **DECLARES_METHOD** -> battleground.components.SequenceComponent.enable (Runtime class dictionary)
- battleground.components.SequenceComponent - **DECLARES_METHOD** -> battleground.components.SequenceComponent.bindAsTerrainEffect (Runtime class dictionary)
- battleground.components.SequenceComponent - **DECLARES_METHOD** -> battleground.components.SequenceComponent._SequenceComponent__startUnchecked (Runtime class dictionary)
- battleground.components.SequenceComponent - **DECLARES_METHOD** -> battleground.components.SequenceComponent.stop (Runtime class dictionary)
- battleground.components.SequenceComponent - **DECLARES_METHOD** -> battleground.components.SequenceComponent.disable (Runtime class dictionary)
- battleground.components.SequenceComponent - **DECLARES_PROPERTY** -> battleground.components.SequenceComponent.sequenceAnimator (Runtime property descriptor)
- battleground.components.SequenceComponent - **DECLARES_METHOD** -> battleground.components.SequenceComponent.unbind (Runtime class dictionary)
- battleground.components.SequenceComponent - **DECLARES_METHOD** -> battleground.components.SequenceComponent.deactivate (Runtime class dictionary)
- battleground.components.SequenceComponent - **DECLARES_METHOD** -> battleground.components.SequenceComponent.bindToModel (Runtime class dictionary)
- battleground.components.SequenceComponent - **DECLARES_METHOD** -> battleground.components.SequenceComponent.start (Runtime class dictionary)
- battleground.components.SequenceComponent - **DECLARES_METHOD** -> battleground.components.SequenceComponent.bindToCompound (Runtime class dictionary)
- battleground.components.SequenceComponent - **DECLARES_METHOD** -> battleground.components.SequenceComponent.setTrigger (Runtime class dictionary)
- battleground.components.SequenceComponent - **DECLARES_METHOD** -> battleground.components.SequenceComponent.destroy (Runtime class dictionary)
- battleground.components.SequenceComponent - **DECLARES_METHOD** -> battleground.components.SequenceComponent.createTerrainEffect (Runtime class dictionary)
- battleground.components.ClientArenaComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- battleground.components.ClientArenaComponent - **DECLARES_METHOD** -> battleground.components.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- battleground.components.ClientArenaComponent - **DECLARES_METHOD** -> battleground.components.ClientArenaComponent.destroy (Runtime class dictionary)
- battleground.components.ClientArenaComponent - **DECLARES_METHOD** -> battleground.components.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- battleground.components.ClientArenaComponent - **DECLARES_METHOD** -> battleground.components.ClientArenaComponent.update (Runtime class dictionary)
- battleground.components.ClientArenaComponent - **DECLARES_METHOD** -> battleground.components.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- battleground.components - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- battleground.components.AvatarRelatedComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- battleground.components.AvatarRelatedComponent - **DECLARES_METHOD** -> battleground.components.AvatarRelatedComponent.activate (Runtime class dictionary)
- battleground.components.AvatarRelatedComponent - **DECLARES_METHOD** -> battleground.components.AvatarRelatedComponent.deactivate (Runtime class dictionary)
- battleground.components.AvatarRelatedComponent - **DECLARES_METHOD** -> battleground.components.AvatarRelatedComponent._initialize (Runtime class dictionary)