# last_stand.last_stand_module

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.last_stand_module
- **Objects:** 17
- **Updated:** 2026-12-02 11:21:37

## Objects

### last_stand.last_stand_module

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/last_stand_module.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CGF", 
    "LSShowEventComponent", 
    "LSShowEventSystem", 
    "LastStandModeModule", 
    "absolute_import", 
    "registerModule"
  ]
}

### last_stand.last_stand_module.LSShowEventComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "lsCtrl", 
    "lsSoundCtrl", 
    "showEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### last_stand.last_stand_module.LSShowEventComponent.showEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.last_stand_module.LSShowEventComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### last_stand.last_stand_module.LSShowEventSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "Reactions", 
    "SelectionAccess", 
    "SelectionActivated", 
    "SelectionDeactivated", 
    "ShowEventActivated", 
    "ShowEventIterate", 
    "ShowEventModelsActivated", 
    "ShowEventRewardActivated", 
    "_onSettingsUpdate", 
    "_updateGameObjectComponent", 
    "_updateVisibility", 
    "hangarLoadingController", 
    "lsCtrl", 
    "onAddedRewardComponent", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onPrbEntitySwitched", 
    "onSelectionAdded", 
    "onSelectionRemoved", 
    "onShowEventAdded", 
    "update"
  ], 
  "bases": [
    "CGF.System", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### last_stand.last_stand_module.LSShowEventSystem._onSettingsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### last_stand.last_stand_module.LSShowEventSystem._updateGameObjectComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventGameObject, queue, selectionAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### last_stand.last_stand_module.LSShowEventSystem._updateVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

**Additional Topics:** Detection and Visibility, Events and Handlers, Platform and System Integration

### last_stand.last_stand_module.LSShowEventSystem.onAddedRewardComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### last_stand.last_stand_module.LSShowEventSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### last_stand.last_stand_module.LSShowEventSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### last_stand.last_stand_module.LSShowEventSystem.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Platform and System Integration

### last_stand.last_stand_module.LSShowEventSystem.onSelectionAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showEventComponent, selectionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### last_stand.last_stand_module.LSShowEventSystem.onSelectionRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showEventComponent, selectionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### last_stand.last_stand_module.LSShowEventSystem.onShowEventAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, q, selectionAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### last_stand.last_stand_module.LSShowEventSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### last_stand.last_stand_module.LastStandModeModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### last_stand.last_stand_module.registerModule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.last_stand_module.LSShowEventComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.last_stand_module.LSShowEventComponent - **DECLARES_METHOD** -> last_stand.last_stand_module.LSShowEventComponent.showEvent (Runtime class dictionary)
- last_stand.last_stand_module.LastStandModeModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.last_stand_module.LSShowEventSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- last_stand.last_stand_module.LSShowEventSystem - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.last_stand_module.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.last_stand_module.LSShowEventSystem.update (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.last_stand_module.LSShowEventSystem.onSelectionAdded (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.last_stand_module.LSShowEventSystem._updateVisibility (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.last_stand_module.LSShowEventSystem.onMappingUnloaded (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.last_stand_module.LSShowEventSystem.onMappingLoaded (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.last_stand_module.LSShowEventSystem._onSettingsUpdate (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.last_stand_module.LSShowEventSystem.onShowEventAdded (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.last_stand_module.LSShowEventSystem.onSelectionRemoved (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.last_stand_module.LSShowEventSystem.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.last_stand_module.LSShowEventSystem._updateGameObjectComponent (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.last_stand_module.LSShowEventSystem.onAddedRewardComponent (Runtime class dictionary)
- last_stand.last_stand_module - **IMPORTS** -> CGF (Runtime module namespace reference)