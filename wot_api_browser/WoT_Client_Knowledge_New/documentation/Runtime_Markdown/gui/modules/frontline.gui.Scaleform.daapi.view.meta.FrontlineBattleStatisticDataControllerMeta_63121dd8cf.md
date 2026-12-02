# frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta
- **Objects:** 47
- **Updated:** 2026-12-02 10:59:06

## Objects

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleStatisticDataControllerMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BattleStatisticsDataController", 
    "FrontlineBattleStatisticDataControllerMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController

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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__canDisplayPMMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__clearMissionConditionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Missions and Objectives

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__clearTeamOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__doFullQuestUIUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__getStatusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__getTeamOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__isEnemyTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onFullConditionsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onHeaderProgressesUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onQuestProgressUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progressID, conditionVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onVOIPChannelStateToggled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__setArenaDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__setPersonalStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__updatePersonalPrebattleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__updateQuestStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__updateSquadRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._createExchangeBroker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exchangeCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._createExchangeCollector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._getArenaWinTextShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Vehicles

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.getStatsCollector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateInvitationsStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vos, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateUsersTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta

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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta.as_setEpicVehiclesStatsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta.as_updateEpicPlayerStatsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta.as_updateEpicVehiclesStatsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta"
}

## Relationships

- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta.as_setEpicVehiclesStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta.as_updateEpicVehiclesStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta.as_updateEpicPlayerStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **INHERITS** -> gui.Scaleform.daapi.view.meta.BattleStatisticDataControllerMeta.BattleStatisticDataControllerMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onVOIPChannelStateToggled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidatePlayerStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__clearMissionConditionState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.updatePriorityChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateArenaInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.stopControl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._getArenaWinTextShort (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateUserTags (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__updateSquadRestrictions (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__clearTeamOverrides (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateInvitationsStatuses (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__doFullQuestUIUpdate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateUsersTags (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__getStatusData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__getTeamOverrides (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateVehiclesInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.updateTriggeredChatCommands (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.updateVehiclesStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.addVehicleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__setPersonalStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.updateVehiclesInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__canDisplayPMMission (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.startControl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onSettingsChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._createExchangeCollector (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateVehicleStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onFullConditionsUpdate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onQuestProgressUpdate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__updateQuestStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onHeaderProgressesUpdate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onVehicleStateUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__setArenaDescription (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__updatePersonalPrebattleID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateVehiclesStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.getStatsCollector (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.getControllerID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._createExchangeBroker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__isEnemyTeam (Runtime class dictionary)