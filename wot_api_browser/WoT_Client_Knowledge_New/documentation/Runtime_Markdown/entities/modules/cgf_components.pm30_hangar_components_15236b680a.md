# cgf_components.pm30_hangar_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.pm30_hangar_components
- **Objects:** 66
- **Updated:** 2026-12-02 10:57:55

## Objects

### cgf_components.pm30_hangar_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/pm30_hangar_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AssemblingStagesComponent", 
    "CGF", 
    "ComponentProperty", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "Fades", 
    "HangarOperationsComponent", 
    "HangarOperationsSystem", 
    "OPERATION", 
    "OPERATION_IDS_RANGE", 
    "PERSONAL_MISSIONS_SUB_HANGAR_IS_READY", 
    "PersonalMissionsSelectionComponent", 
    "STAGES_COMPONENT_FOR_OPERATION", 
    "STAGES_RANGE", 
    "SelectionComponent", 
    "Stages", 
    "VEHICLE_FOR_OPERATION", 
    "absolute_import", 
    "event_bus", 
    "g_eventBus", 
    "getComponentProperties", 
    "registerComponent", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.AssemblingStagesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "cape", 
    "category", 
    "domain", 
    "editorTitle", 
    "stage_0", 
    "stage_0_fade", 
    "stage_1", 
    "stage_10", 
    "stage_10_fade", 
    "stage_11", 
    "stage_11_fade", 
    "stage_12", 
    "stage_12_fade", 
    "stage_13", 
    "stage_13_fade", 
    "stage_14", 
    "stage_14_fade", 
    "stage_15", 
    "stage_15_fade", 
    "stage_1_fade", 
    "stage_2", 
    "stage_2_fade", 
    "stage_3", 
    "stage_3_fade", 
    "stage_4", 
    "stage_4_fade", 
    "stage_5", 
    "stage_5_fade", 
    "stage_6", 
    "stage_6_fade", 
    "stage_7", 
    "stage_7_fade", 
    "stage_8", 
    "stage_8_fade", 
    "stage_9", 
    "stage_9_fade", 
    "support"
  ], 
  "bases": [
    "cgf_components.pm30_hangar_components.Stages"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.ComponentProperty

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.pm30_hangar_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.pm30_hangar_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.pm30_hangar_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.pm30_hangar_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Fades

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "stage_0_fade", 
    "stage_10_fade", 
    "stage_11_fade", 
    "stage_12_fade", 
    "stage_13_fade", 
    "stage_14_fade", 
    "stage_15_fade", 
    "stage_1_fade", 
    "stage_2_fade", 
    "stage_3_fade", 
    "stage_4_fade", 
    "stage_5_fade", 
    "stage_6_fade", 
    "stage_7_fade", 
    "stage_8_fade", 
    "stage_9_fade"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Fades.stage_0_fade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Fades"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Fades.stage_10_fade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Fades"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Fades.stage_11_fade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Fades"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Fades.stage_12_fade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Fades"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Fades.stage_13_fade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Fades"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Fades.stage_14_fade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Fades"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Fades.stage_15_fade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Fades"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Fades.stage_1_fade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Fades"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Fades.stage_2_fade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Fades"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Fades.stage_3_fade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Fades"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Fades.stage_4_fade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Fades"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Fades.stage_5_fade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Fades"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Fades.stage_6_fade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Fades"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Fades.stage_7_fade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Fades"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Fades.stage_8_fade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Fades"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Fades.stage_9_fade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Fades"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.HangarOperationsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "getOperationObject", 
    "operation10", 
    "operation11", 
    "operation8", 
    "operation9"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.HangarOperationsComponent.getOperationObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.HangarOperationsSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "HangarOperationActivated", 
    "HangarOperationDeactivated", 
    "HangarOperationIterate", 
    "MissionSelectionActivated", 
    "MissionSelectionDeactivated", 
    "Reactions", 
    "StagesAccess", 
    "addTimer", 
    "getStagesForOperation", 
    "getVehicleForOperation", 
    "onHangarOperationAdded", 
    "onHangarOperationRemoved", 
    "onSelectionAdded", 
    "onSelectionRemoved", 
    "onVehicleClickAction", 
    "setStagesForOperation", 
    "setVehicleGOForOperation", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.HangarOperationsSystem.addTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timerName, duration, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.HangarOperationsSystem.getStagesForOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.HangarOperationsSystem.getVehicleForOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.HangarOperationsSystem.onHangarOperationAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hangarOperationsComponent, stagesAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.HangarOperationsSystem.onHangarOperationRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stagesAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.HangarOperationsSystem.onSelectionAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.HangarOperationsSystem.onSelectionRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.HangarOperationsSystem.onVehicleClickAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.HangarOperationsSystem.setStagesForOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stagesAccess, operationID, vehicleGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.HangarOperationsSystem.setVehicleGOForOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID, vehicleGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.HangarOperationsSystem.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.HangarOperationsSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.HangarOperationsSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.OPERATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

operation{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.PERSONAL_MISSIONS_SUB_HANGAR_IS_READY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pmSubHangarIsReady

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.PersonalMissionsSelectionComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.STAGES_COMPONENT_FOR_OPERATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

stagesComponentForOperation{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.SelectionComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Stages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "stage_0", 
    "stage_1", 
    "stage_10", 
    "stage_11", 
    "stage_12", 
    "stage_13", 
    "stage_14", 
    "stage_15", 
    "stage_2", 
    "stage_3", 
    "stage_4", 
    "stage_5", 
    "stage_6", 
    "stage_7", 
    "stage_8", 
    "stage_9"
  ], 
  "bases": [
    "cgf_components.pm30_hangar_components.Fades"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Stages.stage_0

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Stages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Stages.stage_1

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Stages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Stages.stage_10

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Stages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Stages.stage_11

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Stages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Stages.stage_12

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Stages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Stages.stage_13

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Stages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Stages.stage_14

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Stages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Stages.stage_15

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Stages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Stages.stage_2

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Stages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Stages.stage_3

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Stages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Stages.stage_4

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Stages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Stages.stage_5

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Stages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Stages.stage_6

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Stages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Stages.stage_7

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Stages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Stages.stage_8

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Stages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.Stages.stage_9

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pm30_hangar_components.Stages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.VEHICLE_FOR_OPERATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehicleForOperation{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### cgf_components.pm30_hangar_components.getComponentProperties

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stageKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.pm30_hangar_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- cgf_components.pm30_hangar_components - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.pm30_hangar_components - **IMPORTS** -> typing (Runtime module namespace reference)
- cgf_components.pm30_hangar_components.PersonalMissionsSelectionComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.pm30_hangar_components.Stages - **INHERITS** -> cgf_components.pm30_hangar_components.Fades (Runtime class __bases__)
- cgf_components.pm30_hangar_components.Stages - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Stages.stage_4 (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Stages - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Stages.stage_5 (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Stages - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Stages.stage_6 (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Stages - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Stages.stage_7 (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Stages - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Stages.stage_0 (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Stages - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Stages.stage_1 (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Stages - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Stages.stage_2 (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Stages - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Stages.stage_3 (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Stages - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Stages.stage_8 (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Stages - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Stages.stage_9 (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Stages - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Stages.stage_14 (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Stages - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Stages.stage_15 (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Stages - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Stages.stage_12 (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Stages - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Stages.stage_13 (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Stages - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Stages.stage_10 (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Stages - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Stages.stage_11 (Runtime class dictionary)
- cgf_components.pm30_hangar_components - **IMPORTS** -> gui.shared.event_bus (Runtime module namespace reference)
- cgf_components.pm30_hangar_components.Fades - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.pm30_hangar_components.Fades - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Fades.stage_9_fade (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Fades - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Fades.stage_11_fade (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Fades - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Fades.stage_12_fade (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Fades - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Fades.stage_6_fade (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Fades - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Fades.stage_15_fade (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Fades - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Fades.stage_4_fade (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Fades - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Fades.stage_3_fade (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Fades - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Fades.stage_8_fade (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Fades - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Fades.stage_7_fade (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Fades - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Fades.stage_14_fade (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Fades - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Fades.stage_10_fade (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Fades - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Fades.stage_0_fade (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Fades - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Fades.stage_2_fade (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Fades - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Fades.stage_1_fade (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Fades - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Fades.stage_5_fade (Runtime class dictionary)
- cgf_components.pm30_hangar_components.Fades - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.Fades.stage_13_fade (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.pm30_hangar_components.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.HangarOperationsSystem.onHangarOperationAdded (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.HangarOperationsSystem.onVehicleClickAction (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.HangarOperationsSystem.update (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.HangarOperationsSystem.getVehicleForOperation (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.HangarOperationsSystem.onSelectionAdded (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.HangarOperationsSystem.onHangarOperationRemoved (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.HangarOperationsSystem.setVehicleGOForOperation (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.HangarOperationsSystem.tick (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.HangarOperationsSystem.onSelectionRemoved (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.HangarOperationsSystem.setStagesForOperation (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.HangarOperationsSystem.addTimer (Runtime class dictionary)
- cgf_components.pm30_hangar_components.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.HangarOperationsSystem.getStagesForOperation (Runtime class dictionary)
- cgf_components.pm30_hangar_components.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.pm30_hangar_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.pm30_hangar_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components.pm30_hangar_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.pm30_hangar_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components.pm30_hangar_components.ComponentProperty - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.pm30_hangar_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.pm30_hangar_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.pm30_hangar_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.pm30_hangar_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.pm30_hangar_components.HangarOperationsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.pm30_hangar_components.HangarOperationsComponent - **DECLARES_METHOD** -> cgf_components.pm30_hangar_components.HangarOperationsComponent.getOperationObject (Runtime class dictionary)
- cgf_components.pm30_hangar_components.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.pm30_hangar_components.AssemblingStagesComponent - **INHERITS** -> cgf_components.pm30_hangar_components.Stages (Runtime class __bases__)
- cgf_components.pm30_hangar_components.SelectionComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.pm30_hangar_components - **IMPORTS** -> Event (Runtime module namespace reference)