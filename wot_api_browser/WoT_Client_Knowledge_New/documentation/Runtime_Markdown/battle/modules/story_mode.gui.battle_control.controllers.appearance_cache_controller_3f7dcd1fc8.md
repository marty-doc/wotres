# story_mode.gui.battle_control.controllers.appearance_cache_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/story_mode.gui.battle_control.controllers.appearance_cache_controller
- **Objects:** 14
- **Updated:** 2026-12-02 11:22:52

## Objects

### story_mode.gui.battle_control.controllers.appearance_cache_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/battle_control/controllers/appearance_cache_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AppearanceCacheController", 
    "EventAppearanceCacheController", 
    "LOGGER_NAME", 
    "_logger", 
    "absolute_import", 
    "getLogger"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.appearance_cache_controller.AppearanceCacheController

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

### story_mode.gui.battle_control.controllers.appearance_cache_controller.AppearanceCacheController.updateSpawnList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spawnListData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.AppearanceCacheController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController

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

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController"
}

**Additional Topics:** Events and Handlers, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController"
}

**Additional Topics:** Events and Handlers, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController._updateSpawnList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spawnListData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.collectPrerequisitesForEventBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (typeDescriptor, outfit, spaceID, isTurretDetached, damageState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.updateSpawnList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.appearance_cache_controller.LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.appearance_cache_controller._logger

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

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.appearance_cache_controller.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

## Relationships

- story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController - **INHERITS** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.updateSpawnList (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController._updateSpawnList (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController._removeListeners (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController._addListeners (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.stopControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.startControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.collectPrerequisitesForEventBattle (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.appearance_cache_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.AppearanceCacheController - **INHERITS** -> gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.AppearanceCacheController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.appearance_cache_controller.AppearanceCacheController.updateSpawnList (Runtime class dictionary)