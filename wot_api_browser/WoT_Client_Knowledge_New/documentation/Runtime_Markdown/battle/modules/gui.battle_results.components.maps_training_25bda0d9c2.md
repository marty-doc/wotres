# gui.battle_results.components.maps_training

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.components.maps_training
- **Objects:** 58
- **Updated:** 2026-12-02 11:04:28

## Objects

### gui.battle_results.components.maps_training

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/components/maps_training.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AccountProgressBlock", 
    "BATTLE_STATS_ICONS", 
    "BATTLE_STATS_KILLS", 
    "BATTLE_STATS_RESULT_FIELDS", 
    "BattleDurationItem", 
    "BattleGoalsBlock", 
    "DoneValueItem", 
    "GeometryIdItem", 
    "IMapsTrainingController", 
    "MAX_SCENARIO_PROGRESS", 
    "MTProgressMixin", 
    "RewardsBlock", 
    "ScenarioProgressBlock", 
    "StatsBlock", 
    "TeamItem", 
    "VehicleBlock", 
    "WasDoneItem", 
    "_BG_FOLDER_PATH", 
    "_BG_IMAGE_FORMAT", 
    "_IMAGES_FOLDER_PATH", 
    "_STAT_FIELD_NAMES", 
    "_STAT_ICON_PATH", 
    "_STAT_ICON_TOOLTIP_PATH", 
    "_logger", 
    "base", 
    "dependency", 
    "getMapsTrainingAwards", 
    "getNonQuestBonuses", 
    "logging", 
    "parseTypeID"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.AccountProgressBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.AccountProgressBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.AccountProgressBlock"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.BATTLE_STATS_KILLS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

kills

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.BattleDurationItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.BattleDurationItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.BattleDurationItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.BattleGoalsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.BattleGoalsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.BattleGoalsBlock"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.DoneValueItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.DoneValueItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.DoneValueItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.GeometryIdItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.GeometryIdItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.GeometryIdItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "onEnter", 
    "onExit", 
    "onUpdated", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.getPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.getSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.getSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.isMapsTrainingEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.isMapsTrainingPrbActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.onEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.preferences

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.requestInitialDataFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Battle Modes and Scenarios

### gui.battle_results.components.maps_training.IMapsTrainingController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.selectMapsTrainingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.setExitSoundState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Sound and Audio, Battle Modes and Scenarios

### gui.battle_results.components.maps_training.IMapsTrainingController.setSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.setSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.setSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.showMapsTrainingQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.IMapsTrainingController.updateSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.maps_training.MAX_SCENARIO_PROGRESS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.MTProgressMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getScenarioData", 
    "mapsTrainingController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.MTProgressMixin._getScenarioData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.MTProgressMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.RewardsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock", 
    "gui.battle_results.components.maps_training.MTProgressMixin"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.RewardsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.RewardsBlock"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.ScenarioProgressBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock", 
    "gui.battle_results.components.maps_training.MTProgressMixin"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.ScenarioProgressBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.ScenarioProgressBlock"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.StatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.StatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.StatsBlock"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.TeamItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.TeamItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.TeamItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.VehicleBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.VehicleBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.VehicleBlock"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.WasDoneItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem", 
    "gui.battle_results.components.maps_training.MTProgressMixin"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.WasDoneItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.maps_training.WasDoneItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training._BG_FOLDER_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../maps/icons/maps_training/battle_result/background/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training._BG_IMAGE_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{team_result}.png

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training._IMAGES_FOLDER_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../maps/icons/maps_training/battle_result/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training._STAT_ICON_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../maps/icons/maps_training/battle_result/{0}.png

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training._STAT_ICON_TOOLTIP_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../maps/icons/maps_training/battle_result/tooltip/{0}.png

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training._logger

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

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.getMapsTrainingAwards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mapRewards, historyBestResult, currentResult, mapComplete)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.maps_training.parseTypeID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_results.components.maps_training.ScenarioProgressBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.maps_training.ScenarioProgressBlock - **INHERITS** -> gui.battle_results.components.maps_training.MTProgressMixin (Runtime class __bases__)
- gui.battle_results.components.maps_training.ScenarioProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.ScenarioProgressBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.maps_training.AccountProgressBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.maps_training.AccountProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.AccountProgressBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.maps_training - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.components.maps_training - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_results.components.maps_training.MTProgressMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.maps_training.MTProgressMixin - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.MTProgressMixin._getScenarioData (Runtime class dictionary)
- gui.battle_results.components.maps_training.BattleDurationItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.maps_training.BattleDurationItem - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.BattleDurationItem._convert (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.battle_results.components.maps_training.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.battle_results.components.maps_training.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.reset (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.battle_results.components.maps_training.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.battle_results.components.maps_training - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_results.components.maps_training.VehicleBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.maps_training.VehicleBlock - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.VehicleBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.maps_training.WasDoneItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.maps_training.WasDoneItem - **INHERITS** -> gui.battle_results.components.maps_training.MTProgressMixin (Runtime class __bases__)
- gui.battle_results.components.maps_training.WasDoneItem - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.WasDoneItem._convert (Runtime class dictionary)
- gui.battle_results.components.maps_training.StatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.maps_training.StatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.StatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.maps_training - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.components.maps_training.DoneValueItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.maps_training.DoneValueItem - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.DoneValueItem._convert (Runtime class dictionary)
- gui.battle_results.components.maps_training.GeometryIdItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.maps_training.GeometryIdItem - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.GeometryIdItem._convert (Runtime class dictionary)
- gui.battle_results.components.maps_training.RewardsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.maps_training.RewardsBlock - **INHERITS** -> gui.battle_results.components.maps_training.MTProgressMixin (Runtime class __bases__)
- gui.battle_results.components.maps_training.RewardsBlock - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.RewardsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.maps_training.BattleGoalsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.maps_training.BattleGoalsBlock - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.BattleGoalsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.maps_training.TeamItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.maps_training.TeamItem - **DECLARES_METHOD** -> gui.battle_results.components.maps_training.TeamItem._convert (Runtime class dictionary)