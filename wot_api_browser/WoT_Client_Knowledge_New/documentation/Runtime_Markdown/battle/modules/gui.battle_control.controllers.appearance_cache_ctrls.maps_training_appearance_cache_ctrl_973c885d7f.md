# gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl
- **Objects:** 12
- **Updated:** 2026-12-02 11:03:58

## Objects

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/maps_training_appearance_cache_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "EventAppearanceCacheController", 
    "MapsTrainingAppearanceCacheController", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "uniprof"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_addListeners", 
    "_removeListeners", 
    "_updateSpawnList", 
    "collectPrerequisitesForEventBattle", 
    "startControl", 
    "stopControl", 
    "updateSpawnList"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController"
}

**Additional Topics:** Events and Handlers, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController"
}

**Additional Topics:** Events and Handlers, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController._updateSpawnList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spawnListData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController.collectPrerequisitesForEventBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (typeDescriptor, outfit, spaceID, isTurretDetached, damageState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController.updateSpawnList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.MapsTrainingAppearanceCacheController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "updateSpawnList"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.MapsTrainingAppearanceCacheController.updateSpawnList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.MapsTrainingAppearanceCacheController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController - **INHERITS** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController.updateSpawnList (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController._updateSpawnList (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController._removeListeners (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController._addListeners (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController.collectPrerequisitesForEventBattle (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.MapsTrainingAppearanceCacheController - **INHERITS** -> gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.MapsTrainingAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.MapsTrainingAppearanceCacheController.updateSpawnList (Runtime class dictionary)