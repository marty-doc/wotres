# arena_component_system.step_repair_point_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/arena_component_system.step_repair_point_component
- **Objects:** 17
- **Updated:** 2026-12-02 10:57:26

## Objects

### arena_component_system.step_repair_point_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/arena_component_system/step_repair_point_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ClientArenaComponent", 
    "Event", 
    "StepRepairPointComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.step_repair_point_component.ClientArenaComponent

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

### arena_component_system.step_repair_point_component.ClientArenaComponent.addSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.step_repair_point_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_component_system.step_repair_point_component.ClientArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.step_repair_point_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### arena_component_system.step_repair_point_component.ClientArenaComponent.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.step_repair_point_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.step_repair_point_component.ClientArenaComponent.removeSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.step_repair_point_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_component_system.step_repair_point_component.ClientArenaComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.step_repair_point_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.step_repair_point_component.StepRepairPointComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "addStepRepairPoint", 
    "destroy", 
    "getClosestRepairPoint", 
    "getRepairPointPlayerAction", 
    "removeStepRepairPoint", 
    "repairPointPlayerActions", 
    "stepRepairPointActiveStateChanged", 
    "stepRepairPointPlayerAction", 
    "stepRepairPoints"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.step_repair_point_component.StepRepairPointComponent.addStepRepairPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepRepairPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.step_repair_point_component.StepRepairPointComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.step_repair_point_component.StepRepairPointComponent.getClosestRepairPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.step_repair_point_component.StepRepairPointComponent.getRepairPointPlayerAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.step_repair_point_component.StepRepairPointComponent.removeStepRepairPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepRepairPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.step_repair_point_component.StepRepairPointComponent.repairPointPlayerActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.step_repair_point_component.StepRepairPointComponent.stepRepairPointActiveStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepRepairPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.step_repair_point_component.StepRepairPointComponent.stepRepairPointPlayerAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime, pointsHealed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.step_repair_point_component.StepRepairPointComponent.stepRepairPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- arena_component_system.step_repair_point_component.StepRepairPointComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.step_repair_point_component.StepRepairPointComponent - **DECLARES_METHOD** -> arena_component_system.step_repair_point_component.StepRepairPointComponent.removeStepRepairPoint (Runtime class dictionary)
- arena_component_system.step_repair_point_component.StepRepairPointComponent - **DECLARES_PROPERTY** -> arena_component_system.step_repair_point_component.StepRepairPointComponent.repairPointPlayerActions (Runtime property descriptor)
- arena_component_system.step_repair_point_component.StepRepairPointComponent - **DECLARES_PROPERTY** -> arena_component_system.step_repair_point_component.StepRepairPointComponent.stepRepairPoints (Runtime property descriptor)
- arena_component_system.step_repair_point_component.StepRepairPointComponent - **DECLARES_METHOD** -> arena_component_system.step_repair_point_component.StepRepairPointComponent.stepRepairPointPlayerAction (Runtime class dictionary)
- arena_component_system.step_repair_point_component.StepRepairPointComponent - **DECLARES_METHOD** -> arena_component_system.step_repair_point_component.StepRepairPointComponent.addStepRepairPoint (Runtime class dictionary)
- arena_component_system.step_repair_point_component.StepRepairPointComponent - **DECLARES_METHOD** -> arena_component_system.step_repair_point_component.StepRepairPointComponent.destroy (Runtime class dictionary)
- arena_component_system.step_repair_point_component.StepRepairPointComponent - **DECLARES_METHOD** -> arena_component_system.step_repair_point_component.StepRepairPointComponent.stepRepairPointActiveStateChanged (Runtime class dictionary)
- arena_component_system.step_repair_point_component.StepRepairPointComponent - **DECLARES_METHOD** -> arena_component_system.step_repair_point_component.StepRepairPointComponent.getRepairPointPlayerAction (Runtime class dictionary)
- arena_component_system.step_repair_point_component.StepRepairPointComponent - **DECLARES_METHOD** -> arena_component_system.step_repair_point_component.StepRepairPointComponent.getClosestRepairPoint (Runtime class dictionary)
- arena_component_system.step_repair_point_component - **IMPORTS** -> Event (Runtime module namespace reference)
- arena_component_system.step_repair_point_component.ClientArenaComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- arena_component_system.step_repair_point_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.step_repair_point_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.step_repair_point_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.step_repair_point_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.step_repair_point_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.step_repair_point_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.step_repair_point_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.step_repair_point_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.step_repair_point_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.step_repair_point_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)