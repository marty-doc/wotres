# gui.Scaleform.daapi.view.battle.classic.stats_exchange

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.classic.stats_exchange
- **Objects:** 83
- **Updated:** 2026-12-02 11:00:42

## Objects

### gui.Scaleform.daapi.view.battle.classic.stats_exchange

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/classic/stats_exchange.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BattleStatisticsDataController", 
    "ChatCommandVO", 
    "ClassicStatisticsDataController", 
    "DynamicVehicleStatsComponent", 
    "FragsCollectableStats", 
    "ISettingsCore", 
    "VehicleSpottedStatus", 
    "absolute_import", 
    "broker", 
    "createExchangeBroker", 
    "defaultdict", 
    "dependency", 
    "vehicle", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_BattleStatisticsDataController__canDisplayPMMission", 
    "_BattleStatisticsDataController__clearMissionConditionState", 
    "_BattleStatisticsDataController__clearTeamOverrides", 
    "_BattleStatisticsDataController__doFullQuestUIUpdate", 
    "_BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr", 
    "_BattleStatisticsDataController__getStatusData", 
    "_BattleStatisticsDataController__getTeamOverrides", 
    "_BattleStatisticsDataController__isEnemyTeam", 
    "_BattleStatisticsDataController__onFullConditionsUpdate", 
    "_BattleStatisticsDataController__onHeaderProgressesUpdate", 
    "_BattleStatisticsDataController__onQuestProgressUpdate", 
    "_BattleStatisticsDataController__onSettingsChanged", 
    "_BattleStatisticsDataController__onVOIPChannelStateToggled", 
    "_BattleStatisticsDataController__onVehicleStateUpdated", 
    "_BattleStatisticsDataController__setArenaDescription", 
    "_BattleStatisticsDataController__setPersonalStatus", 
    "_BattleStatisticsDataController__updatePersonalPrebattleID", 
    "_BattleStatisticsDataController__updateQuestStatus", 
    "_BattleStatisticsDataController__updateSquadRestrictions", 
    "_createExchangeBroker", 
    "_createExchangeCollector", 
    "_dispose", 
    "_getArenaWinTextShort", 
    "_populate", 
    "addVehicleInfo", 
    "getControllerID", 
    "getStatsCollector", 
    "invalidateArenaInfo", 
    "invalidateInvitationsStatuses", 
    "invalidatePlayerStatus", 
    "invalidateUserTags", 
    "invalidateUsersTags", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "lobbyContext", 
    "sessionProvider", 
    "settingsCore", 
    "startControl", 
    "stopControl", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleStatisticDataControllerMeta.BattleStatisticDataControllerMeta", 
    "gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__canDisplayPMMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__clearMissionConditionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Missions and Objectives

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__clearTeamOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__doFullQuestUIUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getStatusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getTeamOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__isEnemyTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onFullConditionsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onHeaderProgressesUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onQuestProgressUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progressID, conditionVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onVOIPChannelStateToggled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__setArenaDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__setPersonalStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updatePersonalPrebattleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updateQuestStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updateSquadRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._createExchangeBroker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exchangeCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._createExchangeCollector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._getArenaWinTextShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Vehicles

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.getStatsCollector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateInvitationsStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vos, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateUsersTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ChatCommandVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "activeChatCommand", 
    "chatCommandFlags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createExchangeBroker", 
    "_createExchangeCollector"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController._createExchangeBroker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exchangeCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController._createExchangeCollector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent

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

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent.addStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vStatsVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_FragsCollectableStats__teamsDeaths", 
    "addVehicleStatsUpdate", 
    "addVehicleStatusUpdate", 
    "clear", 
    "getTotalStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats.addVehicleStatsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO, vStatsVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats.addVehicleStatusUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats.getTotalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor, sessionProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.VehicleSpottedStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT", 
    "SPOTTED", 
    "UNSPOTTED"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.createExchangeBroker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (exchangeCtx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.defaultdict"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.classic.stats_exchange.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.defaultdict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.defaultdict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController._createExchangeCollector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController._createExchangeBroker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent.addStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.VehicleSpottedStatus - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **INHERITS** -> gui.Scaleform.daapi.view.meta.BattleStatisticDataControllerMeta.BattleStatisticDataControllerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onVOIPChannelStateToggled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__clearMissionConditionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.stopControl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._getArenaWinTextShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateUserTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updateSquadRestrictions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__clearTeamOverrides (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateInvitationsStatuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__doFullQuestUIUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateUsersTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getStatusData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getTeamOverrides (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__setPersonalStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__canDisplayPMMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.startControl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._createExchangeCollector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onFullConditionsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onQuestProgressUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updateQuestStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onHeaderProgressesUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__setArenaDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updatePersonalPrebattleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.getStatsCollector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.getControllerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._createExchangeBroker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__isEnemyTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ChatCommandVO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats.addVehicleStatusUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats.addVehicleStatsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats.getTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.confirmChanges (Runtime class dictionary)