# visual_script_client.pet_system_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/visual_script_client.pet_system_blocks
- **Objects:** 118
- **Updated:** 2026-12-02 11:23:36

## Objects

### visual_script_client.pet_system_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/pet_system_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ASPECT", 
    "AnimationStateName", 
    "AnimationStateNameEnum", 
    "Block", 
    "EDITOR_TYPE", 
    "Event", 
    "GenericComponents", 
    "GetIsFirstClickAvailable", 
    "GetPetState", 
    "GetPetStaticTrigger", 
    "GetStorageStaticTrigger", 
    "GetSynergy", 
    "IsInPetFullscreenEventView", 
    "IsInPetStorageView", 
    "Meta", 
    "OnEventShow", 
    "OnFirstClickSend", 
    "OnPetAnimationTriggered", 
    "OnPetCanInteractInHangarStateChanged", 
    "OnPetObjectHover", 
    "OnPetStaticTriggerChanged", 
    "OnPetStorageOpen", 
    "OnStateChanged", 
    "OnStorageStaticTriggerChanged", 
    "OnSynergyChanged", 
    "PetHangarObject", 
    "PetStateBehavior", 
    "PetStaticTrigger", 
    "PetStaticTriggerEnum", 
    "PetSystemMeta", 
    "PetTrigger", 
    "PetTriggerEnum", 
    "SLOT_TYPE", 
    "StorageStaticTrigger", 
    "StorageStaticTriggerEnum", 
    "VScriptEnum", 
    "absolute_import", 
    "dependency", 
    "dependencyImporter", 
    "event_dispatcher", 
    "events", 
    "game_control", 
    "guiShared", 
    "lobby_entry", 
    "ps_states", 
    "shared", 
    "skeletons", 
    "state_machine", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.AnimationStateName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "DISABLED", 
    "HIDDEN", 
    "PROMOTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.AnimationStateNameEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "nameToIndex", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.AnimationStateNameEnum._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.AnimationStateNameEnum"
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.AnimationStateNameEnum.nameToIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.AnimationStateNameEnum"
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.AnimationStateNameEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.AnimationStateNameEnum"
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.AnimationStateNameEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.AnimationStateNameEnum"
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.AnimationStateNameEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.AnimationStateNameEnum"
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Block

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Platform and System Integration

### visual_script_client.pet_system_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Platform and System Integration

### visual_script_client.pet_system_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.pet_system_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### visual_script_client.pet_system_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Security and Validation

### visual_script_client.pet_system_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Security and Validation

### visual_script_client.pet_system_blocks.EDITOR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.GetIsFirstClickAvailable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GetIsFirstClickAvailable__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.GetIsFirstClickAvailable._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.GetIsFirstClickAvailable"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.GetPetState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GetPetState__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.GetPetState._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.GetPetState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.GetPetStaticTrigger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GetPetStaticTrigger__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.GetPetStaticTrigger._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.GetPetStaticTrigger"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.GetStorageStaticTrigger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GetStorageStaticTrigger__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.GetStorageStaticTrigger._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.GetStorageStaticTrigger"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.GetSynergy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GetSynergy__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.GetSynergy._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.GetSynergy"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.IsInPetFullscreenEventView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_IsInPetFullscreenEventView__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.pet_system_blocks.IsInPetFullscreenEventView._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.IsInPetFullscreenEventView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.pet_system_blocks.IsInPetStorageView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_IsInPetStorageView__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### visual_script_client.pet_system_blocks.IsInPetStorageView._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.IsInPetStorageView"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### visual_script_client.pet_system_blocks.Meta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.Meta"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnEventShow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnEventShow__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.pet_system_blocks.OnEventShow._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnEventShow"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.pet_system_blocks.OnFirstClickSend

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnFirstClickSend__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnFirstClickSend._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnFirstClickSend"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetAnimationTriggered

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_OnPetAnimationTriggered__onPetSequence", 
    "_OnPetAnimationTriggered__petController", 
    "_OnPetAnimationTriggered__subscribe", 
    "_OnPetAnimationTriggered__unsubscribe", 
    "_onTrigger", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetAnimationTriggered._OnPetAnimationTriggered__onPetSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetAnimationTriggered"
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetAnimationTriggered._OnPetAnimationTriggered__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetAnimationTriggered"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetAnimationTriggered._OnPetAnimationTriggered__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetAnimationTriggered"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetAnimationTriggered._onTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, trigger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetAnimationTriggered"
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetAnimationTriggered.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetAnimationTriggered"
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetAnimationTriggered.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetAnimationTriggered"
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_OnPetCanInteractInHangarStateChanged__petController", 
    "_execute", 
    "_onUpdateCanInteractInHangar", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged._onUpdateCanInteractInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, canInteract)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetObjectHover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetObjectHover._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetObjectHover"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnPetStaticTriggerChanged__petController", 
    "_onUpdatePetStaticTrigger", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged._onUpdatePetStaticTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, staticTrigger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetStorageOpen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnPetStorageOpen__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnPetStorageOpen._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetStorageOpen"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnStateChanged

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnStateChanged__petController", 
    "_onUpdatePetState", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnStateChanged._onUpdatePetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnStateChanged"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnStateChanged.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnStateChanged"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnStateChanged.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnStateChanged"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnStorageStaticTriggerChanged__petController", 
    "_onUpdateStorageStaticTrigger", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged._onUpdateStorageStaticTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, staticTrigger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnSynergyChanged

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnSynergyChanged__petController", 
    "_onUpdatePetSynergy", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnSynergyChanged._onUpdatePetSynergy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, synergy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnSynergyChanged"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnSynergyChanged.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnSynergyChanged"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.OnSynergyChanged.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.OnSynergyChanged"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetHangarObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "PET", 
    "STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### visual_script_client.pet_system_blocks.PetStateBehavior

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BASIC", 
    "CALM", 
    "HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetStaticTrigger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFK", 
    "EVENT", 
    "IDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetStaticTriggerEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetStaticTriggerEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.PetStaticTriggerEnum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetStaticTriggerEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.PetStaticTriggerEnum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetStaticTriggerEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.PetStaticTriggerEnum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetSystemMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetSystemMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.PetSystemMeta"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetSystemMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.PetSystemMeta"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetSystemMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.PetSystemMeta"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetSystemMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.PetSystemMeta"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetTrigger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "FIRST_CLICK", 
    "FROM_EVENT_SCREEN", 
    "FROM_STORAGE", 
    "LOGIN", 
    "MEDAL", 
    "PBH_HIGHLIGHT", 
    "TO_EVENT_SCREEN", 
    "TO_STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetTriggerEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "nameToIndex", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetTriggerEnum._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.PetTriggerEnum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetTriggerEnum.nameToIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.PetTriggerEnum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetTriggerEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.PetTriggerEnum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetTriggerEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.PetTriggerEnum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.PetTriggerEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.PetTriggerEnum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.SLOT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.StorageStaticTrigger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DISABLED", 
    "EMPTY", 
    "IDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.StorageStaticTriggerEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.StorageStaticTriggerEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.StorageStaticTriggerEnum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.StorageStaticTriggerEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.StorageStaticTriggerEnum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.StorageStaticTriggerEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.StorageStaticTriggerEnum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.VScriptEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "slotType", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.VScriptEnum._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.VScriptEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.VScriptEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.VScriptEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.VScriptEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pet_system_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### visual_script_client.pet_system_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

## Relationships

- visual_script_client.pet_system_blocks.PetHangarObject - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks - **IMPORTS** -> gui.Scaleform.lobby_entry (Runtime module namespace reference)
- visual_script_client.pet_system_blocks.GetPetState - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetPetState - **INHERITS** -> visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetPetState - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.GetPetState._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.StorageStaticTrigger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged - **INHERITS** -> visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged._onUpdateCanInteractInHangar (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged.onFinishScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged.onStartScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.EDITOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- visual_script_client.pet_system_blocks.OnSynergyChanged - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnSynergyChanged - **INHERITS** -> visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnSynergyChanged - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnSynergyChanged.onFinishScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnSynergyChanged - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnSynergyChanged.onStartScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnSynergyChanged - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnSynergyChanged._onUpdatePetSynergy (Runtime class dictionary)
- visual_script_client.pet_system_blocks - **IMPORTS** -> skeletons (Runtime module namespace reference)
- visual_script_client.pet_system_blocks.GetStorageStaticTrigger - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetStorageStaticTrigger - **INHERITS** -> visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetStorageStaticTrigger - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.GetStorageStaticTrigger._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks - **IMPORTS** -> skeletons.gui.game_control (Runtime module namespace reference)
- visual_script_client.pet_system_blocks.OnPetStorageOpen - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetStorageOpen - **INHERITS** -> visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetStorageOpen - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnPetStorageOpen._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.AnimationStateName - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.PetStateBehavior - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks - **IMPORTS** -> gui.impl.lobby.pet_system.states (Runtime module namespace reference)
- visual_script_client.pet_system_blocks.OnPetObjectHover - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetObjectHover - **INHERITS** -> visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetObjectHover - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnPetObjectHover._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.IsInPetFullscreenEventView - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.IsInPetFullscreenEventView - **INHERITS** -> visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.IsInPetFullscreenEventView - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.IsInPetFullscreenEventView._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged - **INHERITS** -> visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged._onUpdateStorageStaticTrigger (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged.onFinishScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged.onStartScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks - **IMPORTS** -> typing (Runtime module namespace reference)
- visual_script_client.pet_system_blocks.PetTriggerEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.pet_system_blocks.PetTriggerEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.PetTriggerEnum.vs_name (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetTriggerEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.PetTriggerEnum.vs_enum (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetTriggerEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.PetTriggerEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetTriggerEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.PetTriggerEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetTriggerEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.PetTriggerEnum.nameToIndex (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetSystemMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.PetSystemMeta - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.PetSystemMeta.blockCategory (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetSystemMeta - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.PetSystemMeta.blockColor (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetSystemMeta - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.PetSystemMeta.blockAspects (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetSystemMeta - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.PetSystemMeta.blockIcon (Runtime class dictionary)
- visual_script_client.pet_system_blocks - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged - **INHERITS** -> visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged._onUpdatePetStaticTrigger (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged.onFinishScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged.onStartScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetAnimationTriggered - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetAnimationTriggered - **INHERITS** -> visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetAnimationTriggered - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnPetAnimationTriggered._onTrigger (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetAnimationTriggered - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnPetAnimationTriggered._OnPetAnimationTriggered__subscribe (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetAnimationTriggered - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnPetAnimationTriggered.onStartScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetAnimationTriggered - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnPetAnimationTriggered._OnPetAnimationTriggered__unsubscribe (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetAnimationTriggered - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnPetAnimationTriggered._OnPetAnimationTriggered__onPetSequence (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetAnimationTriggered - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnPetAnimationTriggered.onFinishScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.GetIsFirstClickAvailable - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetIsFirstClickAvailable - **INHERITS** -> visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetIsFirstClickAvailable - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.GetIsFirstClickAvailable._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnStateChanged - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnStateChanged - **INHERITS** -> visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnStateChanged - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnStateChanged._onUpdatePetState (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnStateChanged - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnStateChanged.onFinishScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnStateChanged - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnStateChanged.onStartScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnFirstClickSend - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnFirstClickSend - **INHERITS** -> visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnFirstClickSend - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnFirstClickSend._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks - **IMPORTS** -> frameworks_common.state_machine (Runtime module namespace reference)
- visual_script_client.pet_system_blocks.AnimationStateNameEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.pet_system_blocks.AnimationStateNameEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.AnimationStateNameEnum.vs_name (Runtime class dictionary)
- visual_script_client.pet_system_blocks.AnimationStateNameEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.AnimationStateNameEnum.vs_enum (Runtime class dictionary)
- visual_script_client.pet_system_blocks.AnimationStateNameEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.AnimationStateNameEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.pet_system_blocks.AnimationStateNameEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.AnimationStateNameEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.pet_system_blocks.AnimationStateNameEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.AnimationStateNameEnum.nameToIndex (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetStaticTrigger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnEventShow - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnEventShow - **INHERITS** -> visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnEventShow - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.OnEventShow._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.IsInPetStorageView - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.IsInPetStorageView - **INHERITS** -> visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.IsInPetStorageView - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.IsInPetStorageView._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.Block - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.pet_system_blocks - **IMPORTS** -> gui.shared (Runtime module namespace reference)
- visual_script_client.pet_system_blocks.VScriptEnum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.VScriptEnum.slotType (Runtime class dictionary)
- visual_script_client.pet_system_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script_client.pet_system_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.pet_system_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script_client.pet_system_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.pet_system_blocks - **IMPORTS** -> gui.shared (Runtime module namespace reference)
- visual_script_client.pet_system_blocks - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- visual_script_client.pet_system_blocks.GetSynergy - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetSynergy - **INHERITS** -> visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetSynergy - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.GetSynergy._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.pet_system_blocks.StorageStaticTriggerEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.pet_system_blocks.StorageStaticTriggerEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.StorageStaticTriggerEnum.vs_name (Runtime class dictionary)
- visual_script_client.pet_system_blocks.StorageStaticTriggerEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.StorageStaticTriggerEnum.vs_enum (Runtime class dictionary)
- visual_script_client.pet_system_blocks.StorageStaticTriggerEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.StorageStaticTriggerEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetTrigger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.PetStaticTriggerEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.pet_system_blocks.PetStaticTriggerEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.PetStaticTriggerEnum.vs_name (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetStaticTriggerEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.PetStaticTriggerEnum.vs_enum (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetStaticTriggerEnum - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.PetStaticTriggerEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.pet_system_blocks.GetPetStaticTrigger - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetPetStaticTrigger - **INHERITS** -> visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetPetStaticTrigger - **DECLARES_METHOD** -> visual_script_client.pet_system_blocks.GetPetStaticTrigger._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- visual_script_client.pet_system_blocks - **IMPORTS** -> Event (Runtime module namespace reference)