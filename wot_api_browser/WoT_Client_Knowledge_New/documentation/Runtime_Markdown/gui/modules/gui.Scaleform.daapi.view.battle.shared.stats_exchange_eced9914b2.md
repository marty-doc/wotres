# gui.Scaleform.daapi.view.battle.shared.stats_exchange

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.stats_exchange
- **Objects:** 44
- **Updated:** 2026-12-02 11:00:52

## Objects

### gui.Scaleform.daapi.view.battle.shared.stats_exchange

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BattleStatisticsDataController", 
    "absolute_import", 
    "broker", 
    "createExchangeBroker", 
    "player", 
    "stats_ctrl", 
    "vehicle", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController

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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__canDisplayPMMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__clearMissionConditionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Missions and Objectives

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__clearTeamOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__doFullQuestUIUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getStatusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getTeamOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__isEnemyTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onFullConditionsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onHeaderProgressesUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onQuestProgressUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progressID, conditionVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onVOIPChannelStateToggled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__setArenaDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__setPersonalStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updatePersonalPrebattleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updateQuestStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updateSquadRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._createExchangeBroker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exchangeCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._createExchangeCollector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._getArenaWinTextShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Vehicles

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.getStatsCollector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateInvitationsStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vos, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateUsersTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.createExchangeBroker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (exchangeCtx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.stats_exchange - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.player (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **INHERITS** -> gui.Scaleform.daapi.view.meta.BattleStatisticDataControllerMeta.BattleStatisticDataControllerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onVOIPChannelStateToggled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__clearMissionConditionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.stopControl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._getArenaWinTextShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateUserTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updateSquadRestrictions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__clearTeamOverrides (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateInvitationsStatuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__doFullQuestUIUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateUsersTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getStatusData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getTeamOverrides (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__setPersonalStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__canDisplayPMMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.startControl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._createExchangeCollector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onFullConditionsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onQuestProgressUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updateQuestStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onHeaderProgressesUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__setArenaDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updatePersonalPrebattleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.getStatsCollector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.getControllerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._createExchangeBroker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__isEnemyTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle (Runtime module namespace reference)