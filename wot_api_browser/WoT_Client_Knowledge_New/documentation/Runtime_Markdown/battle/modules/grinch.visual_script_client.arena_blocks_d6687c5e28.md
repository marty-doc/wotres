# grinch.visual_script_client.arena_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/grinch.visual_script_client.arena_blocks
- **Objects:** 101
- **Updated:** 2026-12-02 11:00:32

## Objects

### grinch.visual_script_client.arena_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/visual_script_client/arena_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ASPECT", 
    "ArenaMeta", 
    "BigWorld", 
    "Block", 
    "CGFMeta", 
    "CacheGameObjects", 
    "ClearCacheGameObjects", 
    "DetachFromHierarchy", 
    "DynamicComponentTracker", 
    "GameObjectWrapper", 
    "GetPlayerTeam", 
    "GetVehicleClass", 
    "GrinchClientArenaComponents", 
    "InitParam", 
    "OnDynamicComponentCreatedOnVehicle", 
    "OnDynamicComponentDestroyedOnVehicle", 
    "RetrieveVisualStateGO", 
    "SLOT_TYPE", 
    "StoreVisualStateGO", 
    "WaitForAppearanceLoaded", 
    "_logger", 
    "absolute_import", 
    "arrayOf", 
    "g_playerEvents", 
    "logging", 
    "partial", 
    "safeWeakProxy", 
    "typing"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.ASPECT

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.ArenaMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.ArenaMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.ArenaMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.ArenaMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.ArenaMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.ArenaMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.ArenaMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.Block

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Controls and Input

### grinch.visual_script_client.arena_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.visual_script_client.arena_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.visual_script_client.arena_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### grinch.visual_script_client.arena_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### grinch.visual_script_client.arena_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### grinch.visual_script_client.arena_blocks.CGFMeta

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.CGFMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.CGFMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.CGFMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.CGFMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.CGFMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.CGFMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.CGFMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.CGFMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.CacheGameObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_execute", 
    "blockAspects", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.cgf_blocks.CGFMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.CacheGameObjects._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.CacheGameObjects"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.CacheGameObjects.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.CacheGameObjects"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.CacheGameObjects.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.CacheGameObjects"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.ClearCacheGameObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_execute", 
    "blockAspects", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.cgf_blocks.CGFMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.ClearCacheGameObjects._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.ClearCacheGameObjects"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.ClearCacheGameObjects.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.ClearCacheGameObjects"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.ClearCacheGameObjects.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.ClearCacheGameObjects"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.DetachFromHierarchy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_exec", 
    "blockAspects", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.cgf_blocks.CGFMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.DetachFromHierarchy._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.DetachFromHierarchy"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.DetachFromHierarchy.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.DetachFromHierarchy"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.DetachFromHierarchy.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.DetachFromHierarchy"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_DynamicComponentTracker__notifyExistingComponents", 
    "_DynamicComponentTracker__onAvatarReady", 
    "_DynamicComponentTracker__onDynamicComponentCreated", 
    "_DynamicComponentTracker__onDynamicComponentDestroyed", 
    "_DynamicComponentTracker__onVehicleEnterWorld", 
    "_DynamicComponentTracker__onVehicleLeaveWorld", 
    "_DynamicComponentTracker__subscribe", 
    "_DynamicComponentTracker__unsubscribe", 
    "blockAspects", 
    "blockIcon", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__notifyExistingComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onVehicleEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onVehicleLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.GameObjectWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.GetPlayerTeam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.GetPlayerTeam._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.GetPlayerTeam"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.GetPlayerTeam.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.GetPlayerTeam"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.GetVehicleClass

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### grinch.visual_script_client.arena_blocks.GetVehicleClass._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.GetVehicleClass"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### grinch.visual_script_client.arena_blocks.GetVehicleClass.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.GetVehicleClass"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### grinch.visual_script_client.arena_blocks.GrinchClientArenaComponents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH_VISUAL_STATE_GO_STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.InitParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_OnDynamicComponentCreatedOnVehicle__onCreated", 
    "blockAspects", 
    "blockIcon", 
    "captionText", 
    "componentName", 
    "initParams", 
    "onFinishScript", 
    "onStartScript", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle._OnDynamicComponentCreatedOnVehicle__onCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.componentName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_OnDynamicComponentDestroyedOnVehicle__onDestroyed", 
    "_OnDynamicComponentDestroyedOnVehicle__onVehicleLeave", 
    "blockAspects", 
    "blockIcon", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle._OnDynamicComponentDestroyedOnVehicle__onDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle._OnDynamicComponentDestroyedOnVehicle__onVehicleLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_RetrieveVisualStateGO__execute", 
    "blockAspects", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO._RetrieveVisualStateGO__execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.SLOT_TYPE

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.StoreVisualStateGO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_StoreVisualStateGO__execute", 
    "blockAspects", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### grinch.visual_script_client.arena_blocks.StoreVisualStateGO._StoreVisualStateGO__execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.StoreVisualStateGO"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### grinch.visual_script_client.arena_blocks.StoreVisualStateGO.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.StoreVisualStateGO"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### grinch.visual_script_client.arena_blocks.StoreVisualStateGO.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.StoreVisualStateGO"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_doTimeout", 
    "_execute", 
    "_isVehicleAppearanceConstructed", 
    "_onCompoundReady", 
    "_registerCallbacks", 
    "_unsubscribeCallbacks", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.cgf_blocks.CGFMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._doTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._isVehicleAppearanceConstructed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded"
}

**Additional Topics:** Vehicles, Client-Server Communication, Vehicle Customization, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._onCompoundReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, isCompoundReady)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._registerCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, Events and Handlers

### grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._unsubscribeCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicle Customization, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables

### grinch.visual_script_client.arena_blocks._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### grinch.visual_script_client.arena_blocks.arrayOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.g_playerEvents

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.visual_script_client.arena_blocks.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### grinch.visual_script_client.arena_blocks.safeWeakProxy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded - **INHERITS** -> visual_script.cgf_blocks.CGFMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._isVehicleAppearanceConstructed (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._doTimeout (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._execute (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._registerCallbacks (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._unsubscribeCallbacks (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._onCompoundReady (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.CGFMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.CGFMeta - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.CGFMeta.blockCategory (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.CGFMeta - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.CGFMeta.blockColor (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.CGFMeta - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.CGFMeta.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.CGFMeta - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.CGFMeta.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.ClearCacheGameObjects - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.ClearCacheGameObjects - **INHERITS** -> visual_script.cgf_blocks.CGFMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.ClearCacheGameObjects - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.ClearCacheGameObjects._execute (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.ClearCacheGameObjects - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.ClearCacheGameObjects.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.ClearCacheGameObjects - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.ClearCacheGameObjects.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__notifyExistingComponents (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onAvatarReady (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.DynamicComponentTracker.onStartScript (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onDynamicComponentDestroyed (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.DynamicComponentTracker.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onVehicleLeaveWorld (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onVehicleEnterWorld (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.DynamicComponentTracker.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__unsubscribe (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onDynamicComponentCreated (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__subscribe (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.DynamicComponentTracker.onFinishScript (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.CacheGameObjects - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.CacheGameObjects - **INHERITS** -> visual_script.cgf_blocks.CGFMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.CacheGameObjects - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.CacheGameObjects._execute (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.CacheGameObjects - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.CacheGameObjects.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.CacheGameObjects - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.CacheGameObjects.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle._OnDynamicComponentCreatedOnVehicle__onCreated (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.onStartScript (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.onFinishScript (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle - **DECLARES_PROPERTY** -> grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.componentName (Runtime property descriptor)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.captionText (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.validate (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.initParams (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.GrinchClientArenaComponents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle._OnDynamicComponentDestroyedOnVehicle__onVehicleLeave (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle.onFinishScript (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle._OnDynamicComponentDestroyedOnVehicle__onDestroyed (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle.onStartScript (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.Block._getInitParams (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.Block.onStartScript (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.Block.blockId (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.Block.validateAllRequired (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.Block.validate (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.Block._writeLog (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.Block.planName (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.Block._getSlots (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.Block.onFinishScript (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.Block.captionText (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.GetPlayerTeam - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.GetPlayerTeam - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.GetPlayerTeam - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.GetPlayerTeam._execute (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.GetPlayerTeam - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.GetPlayerTeam.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.visual_script_client.arena_blocks.StoreVisualStateGO - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.StoreVisualStateGO - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.StoreVisualStateGO - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.StoreVisualStateGO._StoreVisualStateGO__execute (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.StoreVisualStateGO - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.StoreVisualStateGO.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.StoreVisualStateGO - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.StoreVisualStateGO.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.InitParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.visual_script_client.arena_blocks.GetVehicleClass - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.GetVehicleClass - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.GetVehicleClass - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.GetVehicleClass._execute (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.GetVehicleClass - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.GetVehicleClass.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.GameObjectWrapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.DetachFromHierarchy - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.DetachFromHierarchy - **INHERITS** -> visual_script.cgf_blocks.CGFMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.DetachFromHierarchy - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.DetachFromHierarchy.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DetachFromHierarchy - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.DetachFromHierarchy._exec (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DetachFromHierarchy - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.DetachFromHierarchy.validate (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.visual_script_client.arena_blocks - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO._RetrieveVisualStateGO__execute (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- grinch.visual_script_client.arena_blocks.ArenaMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.ArenaMeta - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.ArenaMeta.blockCategory (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.ArenaMeta - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.ArenaMeta.blockColor (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.ArenaMeta - **DECLARES_METHOD** -> grinch.visual_script_client.arena_blocks.ArenaMeta.blockIcon (Runtime class dictionary)