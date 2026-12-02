# frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange
- **Objects:** 31
- **Updated:** 2026-12-02 10:59:04

## Objects

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_stats_exchange.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DynamicVehicleStatsComponent", 
    "EPIC_BATTLE_KEYS", 
    "EPIC_BATTLE_TEAM_ID", 
    "EpicStatsComponent", 
    "FrontlineBattleStatisticDataControllerMeta", 
    "FrontlineStatisticsDataController", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "broker", 
    "createExchangeBroker", 
    "logging", 
    "vehicle", 
    "vos_collections"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_chatCommand", 
    "_chatCommandFlags", 
    "_frags", 
    "_spottedStatus", 
    "addStats", 
    "clear", 
    "get", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent.addStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vStatsVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HAS_RESPAWNS", 
    "PHYSICAL_SECTOR", 
    "PLAYER_GROUP", 
    "RANK", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS.getKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS.getSortingKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_TEAM_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_hasRespawns", 
    "_lane", 
    "_rank", 
    "addStats", 
    "clear", 
    "get"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent.addStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vStatsVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setEpicVehiclesStatsS", 
    "as_updateEpicPlayerStatsS", 
    "as_updateEpicVehiclesStatsS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta.as_setEpicVehiclesStatsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta.as_updateEpicPlayerStatsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta.as_updateEpicVehiclesStatsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_FrontlineStatisticsDataController__getStatsComponentClass", 
    "_FrontlineStatisticsDataController__onPlayerStatsUpdated", 
    "_createExchangeBroker", 
    "_createExchangeCollector", 
    "_populate", 
    "as_setFragsS", 
    "as_updateVehiclesStatsS", 
    "invalidateArenaInfo", 
    "invalidateVehicleStatus", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta"
  ]
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._FrontlineStatisticsDataController__getStatsComponentClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._FrontlineStatisticsDataController__onPlayerStatsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._createExchangeBroker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exchangeCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._createExchangeCollector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.as_setFragsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.as_updateVehiclesStatsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange._logger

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.createExchangeBroker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (exchangeCtx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent.get (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent.clear (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent.addStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange - **IMPORTS** -> logging (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController - **INHERITS** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.as_setFragsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._FrontlineStatisticsDataController__getStatsComponentClass (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.as_updateVehiclesStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._createExchangeCollector (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.invalidateVehicleStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.invalidateArenaInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.stopControl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.startControl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._FrontlineStatisticsDataController__onPlayerStatsUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._createExchangeBroker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta.as_setEpicVehiclesStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta.as_updateEpicVehiclesStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta.as_updateEpicPlayerStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange - **IMPORTS** -> gui.battle_control.arena_info.vos_collections (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_TEAM_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS.getSortingKeys (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS.getKeys (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent.addStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent.get (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent.clear (Runtime class dictionary)