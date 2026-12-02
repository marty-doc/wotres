# gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl
- **Objects:** 284
- **Updated:** 2026-12-02 11:00:53

## Objects

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleStatisticDataControllerMeta", 
    "BattleStatisticsDataController", 
    "BigWorld", 
    "GAME", 
    "GRAPHICS", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "INGAME_GUI", 
    "INVALIDATE_OP", 
    "ISettingsCore", 
    "IVehiclesAndPersonalInvitationsController", 
    "MISSIONS_STATES", 
    "PERSONAL_MISSIONS_30", 
    "PERSONAL_STATUS", 
    "RES_ICONS", 
    "VEHICLE_VIEW_STATE", 
    "_BOOL_SETTING_TO_BIT", 
    "_createExchangeCtx", 
    "_makePersonalStatusFromSettingsDiff", 
    "_makePersonalStatusFromSettingsStorage", 
    "absolute_import", 
    "broker", 
    "dependency", 
    "g_messengerEvents", 
    "icons", 
    "team_overrides", 
    "text_styles", 
    "viewitems", 
    "vos_collections"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "as_addVehiclesInfoS", 
    "as_refreshS", 
    "as_resetFragsS", 
    "as_setArenaInfoS", 
    "as_setFragsS", 
    "as_setPersonalStatusS", 
    "as_setQuestStatusS", 
    "as_setQuestsInfoS", 
    "as_setUserTagsS", 
    "as_setVehiclesDataS", 
    "as_updateInvitationsStatusesS", 
    "as_updatePersonalStatusS", 
    "as_updatePlayerStatusS", 
    "as_updatePriorityChatCommandS", 
    "as_updateQuestHeaderProgressS", 
    "as_updateQuestProgressS", 
    "as_updateTriggeredChatCommandsS", 
    "as_updateUserTagsS", 
    "as_updateVehicleStatusS", 
    "as_updateVehiclesInfoS", 
    "as_updateVehiclesStatsS", 
    "onRefreshComplete"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_addVehiclesInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_refreshS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_resetFragsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setArenaInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setFragsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setPersonalStatusS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bitmask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setQuestStatusS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setQuestsInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, setForce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setUserTagsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setVehiclesDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateInvitationsStatusesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updatePersonalStatusS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updatePlayerStatusS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updatePriorityChatCommandS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateQuestHeaderProgressS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, headerProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateQuestProgressS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condID, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateTriggeredChatCommandsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateUserTagsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateVehicleStatusS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateVehiclesInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, upVehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateVehiclesStatsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.onRefreshComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController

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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__canDisplayPMMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__clearMissionConditionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Missions and Objectives

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__clearTeamOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__doFullQuestUIUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__getStatusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__getTeamOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__isEnemyTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onFullConditionsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onHeaderProgressesUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onQuestProgressUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progressID, conditionVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onVOIPChannelStateToggled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__setArenaDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__setPersonalStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__updatePersonalPrebattleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__updateQuestStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__updateSquadRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._createExchangeBroker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exchangeCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._createExchangeCollector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._getArenaWinTextShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Vehicles

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.getStatsCollector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateInvitationsStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vos, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateUsersTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "BORDERLESS_SIZE", 
    "BRIGHTNESS_CORRECTION", 
    "COLOR_BLIND", 
    "COLOR_FILTER_IMAGES", 
    "COLOR_FILTER_INTENSITY", 
    "COLOR_FILTER_SETTING", 
    "COLOR_GRADING_TECHNIQUE", 
    "CONTRAST_CORRECTION", 
    "CUSTOM_AA_MODE", 
    "DECOR_LEVEL", 
    "DRR_AUTOSCALER_ENABLED", 
    "DYNAMIC_FOV_ENABLED", 
    "DYNAMIC_RENDERER", 
    "EFFECTS_QUALITY", 
    "FAR_PLANE", 
    "FLORA_QUALITY", 
    "FOV", 
    "GAMMA_SETTING", 
    "GRAPHICS_QUALITY_HD_SD", 
    "GRAPHICS_QUALITY_HD_SD_HIGH", 
    "GRAPHICS_SETTINGS_LIST", 
    "HAVOK_ENABLED", 
    "HAVOK_QUALITY", 
    "IGB_HARDWARE_ACCELERATION", 
    "INCREASE_EFFECTS_CONTRAST_ENABLED", 
    "INTERFACE_SCALE", 
    "IS_SD_QUALITY", 
    "LIGHTING_QUALITY", 
    "MONITOR", 
    "MOTION_BLUR_QUALITY", 
    "MSAA_QUALITY", 
    "NATIVE_RESOLUTION", 
    "OBJECT_LOD", 
    "POST_PROCESSING_QUALITY", 
    "PRESETS", 
    "QUALITY_PRESET", 
    "REFRESH_RATE", 
    "RENDER_PIPELINE", 
    "RENDER_PIPELINE_QUALITY", 
    "RESOLUTION", 
    "SATURATION_CORRECTON", 
    "SEMITRANSPARENT_LEAVES_ENABLED", 
    "SHADER_DEBUG", 
    "SHADOWS_QUALITY", 
    "SHOW_PREBATTLE_HIGHLIGHTS", 
    "SNIPER_MODE_EFFECTS_QUALITY", 
    "SNIPER_MODE_GRASS_ENABLED", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_MODE_TERRAIN_TESSELLATION_ENABLED", 
    "SPEEDTREE_QUALITY", 
    "TERRAIN_QUALITY", 
    "TERRAIN_TESSELLATION_ENABLED", 
    "TESSELLATION_SUPPORTED", 
    "TEXTURE_QUALITY", 
    "TRACK_PHYSICS_QUALITY", 
    "TRIPLE_BUFFERED", 
    "VEHICLE_DUST_ENABLED", 
    "VEHICLE_TRACES_ENABLED", 
    "VERTICAL_SYNC", 
    "VIDEO_MODE", 
    "VISIBILITY_TUNNEL", 
    "WATER_QUALITY", 
    "WINDOW_MODE", 
    "WINDOW_SIZE", 
    "getColorSettings", 
    "getCustomColorSettings", 
    "getScreenConstants", 
    "presets"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1095, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_NOCLAN", 
    "DYNAMICSQUAD_ALLY_DISABLED", 
    "DYNAMICSQUAD_ALLY_RECEIVED", 
    "DYNAMICSQUAD_ALLY_WASSENT", 
    "DYNAMICSQUAD_ENEMY_ADD", 
    "DYNAMICSQUAD_ENEMY_DISABLED", 
    "DYNAMICSQUAD_ENEMY_RECEIVED", 
    "DYNAMICSQUAD_ENEMY_WASSENT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYLEFT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYRIGHT", 
    "DYNAMICSQUAD_INVITE", 
    "EFFICIENCYRIBBONS_AIRSTRIKEDMG", 
    "EFFICIENCYRIBBONS_ARMOR", 
    "EFFICIENCYRIBBONS_ARTILLERYDMG", 
    "EFFICIENCYRIBBONS_ASSISTBYABILITY", 
    "EFFICIENCYRIBBONS_ASSISTSPOT", 
    "EFFICIENCYRIBBONS_ASSISTSTUN", 
    "EFFICIENCYRIBBONS_ASSISTTRACK", 
    "EFFICIENCYRIBBONS_BERSERKER", 
    "EFFICIENCYRIBBONS_BONUSRIBBON", 
    "EFFICIENCYRIBBONS_BURN", 
    "EFFICIENCYRIBBONS_CANNONDMG", 
    "EFFICIENCYRIBBONS_CAPTURE", 
    "EFFICIENCYRIBBONS_CRITS", 
    "EFFICIENCYRIBBONS_DAMAGE", 
    "EFFICIENCYRIBBONS_DAMAGEBYBATTLESHIP", 
    "EFFICIENCYRIBBONS_DAMAGEBYDESTROYER", 
    "EFFICIENCYRIBBONS_DAMAGEBYMINEFIELD", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_DEATHZONE", 
    "EFFICIENCYRIBBONS_DEFENCE", 
    "EFFICIENCYRIBBONS_DEFENDERBONUS", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDAMAGED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDESTROYED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLESDEFENDED", 
    "EFFICIENCYRIBBONS_ENEMYSECTORCAPTURED", 
    "EFFICIENCYRIBBONS_ENUM", 
    "EFFICIENCYRIBBONS_FIREDAMAGEZONE", 
    "EFFICIENCYRIBBONS_HEALTHADDED", 
    "EFFICIENCYRIBBONS_HEROCKET", 
    "EFFICIENCYRIBBONS_KILL", 
    "EFFICIENCYRIBBONS_MINEFIELDZONE", 
    "EFFICIENCYRIBBONS_RAM", 
    "EFFICIENCYRIBBONS_RECEIVEDBURN", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_RECEIVEDBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYMINEFIELD", 
    "EFFICIENCYRIBBONS_RECEIVEDBYSMOKE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_RECEIVEDCRITS", 
    "EFFICIENCYRIBBONS_RECEIVEDDAMAGE", 
    "EFFICIENCYRIBBONS_RECEIVEDDMGBYSPAWNEDBOT", 
    "EFFICIENCYRIBBONS_RECEIVEDHEROCKET", 
    "EFFICIENCYRIBBONS_RECEIVEDRAM", 
    "EFFICIENCYRIBBONS_RECEIVEDWORLDCOLLISION", 
    "EFFICIENCYRIBBONS_SPAWNEDBOTDMG", 
    "EFFICIENCYRIBBONS_SPOTTED", 
    "EFFICIENCYRIBBONS_STATICDEATHZONE", 
    "EFFICIENCYRIBBONS_STUN", 
    "EFFICIENCYRIBBONS_VEHICLERECOVERY", 
    "EFFICIENCYRIBBONS_WORLDCOLLISION", 
    "EFFICIENCYRIBBONS_ZONEBLIZZARD", 
    "EFFICIENCYRIBBONS_ZONEFIRE", 
    "EFFICIENCYRIBBONS_ZONEFOG", 
    "EFFICIENCYRIBBONS_ZONERAIN", 
    "EFFICIENCYRIBBONS_ZONESANDSTORM", 
    "EFFICIENCYRIBBONS_ZONESMOKE", 
    "EFFICIENCYRIBBONS_ZONETORNADO", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_NOTE", 
    "FLAGNOTIFICATION_FLAGABSORBED", 
    "FLAGNOTIFICATION_FLAGCAPTURED", 
    "FLAGNOTIFICATION_FLAGDELIVERED", 
    "FLAGNOTIFICATION_FLAGINBASE", 
    "FLAGS_TIMER", 
    "FORTCONSUMABLES_TIMER_POSTFIX", 
    "GRILLE_STATUS_RELOAD", 
    "GRILLE_STATUS_SPEEDLIMIT", 
    "HELPSCREEN_HINT_DESCRIPTION", 
    "HELPSCREEN_HINT_PRESS", 
    "HELPSCREEN_MAPBOX_DESCRIPTION", 
    "HELPSCREEN_MAPBOX_PRESS", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_ENTER", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITPILLBOX", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITSIEGE", 
    "HELPSCREEN_PILLBOX_NOBINDING", 
    "HELPSCREEN_PILLBOX_PRESS", 
    "HINT_NOBINDINGKEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.chat_example

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.chat_shortcuts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.efficiencyribbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.getRewardWindowBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.getRewardWindowDescText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.getRewardWindowHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.getRewardWindowSubHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.siegeModeHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INVALIDATE_OP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "INVITATION_DELIVERY_STATUS", 
    "NONE", 
    "PLAYER_STATUS", 
    "PREBATTLE_CHANGED", 
    "SORTING", 
    "VEHICLE_INFO", 
    "VEHICLE_ISTATS", 
    "VEHICLE_STATS", 
    "VEHICLE_STATUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IVehiclesAndPersonalInvitationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getCtrlScope"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController", 
    "gui.battle_control.arena_info.interfaces.IPersonalInvitationsController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IVehiclesAndPersonalInvitationsController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IVehiclesAndPersonalInvitationsController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.MISSIONS_STATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPLETED", 
    "DISABLED", 
    "EVENT_STATUS", 
    "FULL_COMPLETED", 
    "IN_PROGRESS", 
    "IS_ON_PAUSE", 
    "NONE", 
    "NOT_AVAILABLE", 
    "WRONG_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.PERSONAL_MISSIONS_30

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 273, 
  "attribute_names": [
    "CAMPAIGNSELECTOR_COMPLETEDALL_SUBTITLE", 
    "CAMPAIGNSELECTOR_COMPLETEDALL_TITLE", 
    "CAMPAIGNSELECTOR_LOCKED", 
    "CAMPAIGNSELECTOR_OPERATION_TOOLTIP_LOCKED", 
    "CAMPAIGNSELECTOR_STATUS_BUTTON_ACTIVATE", 
    "CAMPAIGNSELECTOR_STATUS_BUTTON_SWITCHCAMPAIGN", 
    "CAMPAIGNSELECTOR_STATUS_BUTTON_SWITCHCAMPAIGNS", 
    "CAMPAIGNSELECTOR_STATUS_BUTTON_TOOLTIP", 
    "CAMPAIGNSELECTOR_STATUS_COMPLETED_FIRSTTWO", 
    "CAMPAIGNSELECTOR_STATUS_COMPLETED_THIRD", 
    "CAMPAIGNSELECTOR_STATUS_TEXT_ACTIVATE", 
    "CAMPAIGNSELECTOR_STATUS_TEXT_SWITCHCAMPAIGN", 
    "CAMPAIGNSELECTOR_STATUS_TEXT_SWITCHCAMPAIGNS", 
    "CAMPAIGNSELECTOR_STATUS_TOOLTIP_FIRSTTWO", 
    "CAMPAIGNSELECTOR_STATUS_TOOLTIP_THIRD", 
    "CAMPAIGNSELECTOR_STATUS_TOOLTIP_TITLE", 
    "COMMON_CATEGORY_ASSAULT", 
    "COMMON_CATEGORY_SNIPER", 
    "COMMON_CATEGORY_SUPPORT", 
    "COMMON_ROLE_ASSAULT", 
    "COMMON_ROLE_BREAKTHROUGH", 
    "COMMON_ROLE_SNIPER", 
    "COMMON_ROLE_SUPPORT", 
    "COMMON_ROLE_UNIVERSAL", 
    "CONDITIONS_REQUIREDVEHICLE_BOTTOMLABEL", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_1", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_10", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_11", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_12", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_13", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_14", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_15", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_2", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_3", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_4", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_5", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_6", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_7", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_8", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_9", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_1", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_10", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_11", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_12", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_13", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_14", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_15", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_2", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_3", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_4", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_5", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_6", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_7", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_8", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_9", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_1", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_10", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_11", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_12", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_13", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_14", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_15", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_2", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_3", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_4", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_5", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_6", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_7", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_8", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_9", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_1", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_10", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_11", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_12", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_13", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_14", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_15", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_2", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_3", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_4", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_5", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_6", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_7", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_8", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_9", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_1", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_10", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_11", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_12", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_13", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_14", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_15", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_2", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_3", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_4", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_5", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_6", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_7", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_8", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_9", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_1", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_10", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_11", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_12", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_13", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_14", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_15", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_2", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_3", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_4", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_5", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_6", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_7", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_8", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_9", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_1", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_10", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_11", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_12", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_13", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_14", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_15", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_2", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_3", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_4", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_5", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_6", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_7", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_8", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_9", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_1", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_10", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_11", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_12", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_13", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_14", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_15", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_2", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_3", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_4", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_5", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_6", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_7", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_8", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_9", 
    "MAIN_ADDITIONALMISSION_TEXT_COMPLETED", 
    "MAIN_ADDITIONALMISSION_TEXT_DAILY", 
    "MAIN_ADDITIONALMISSION_TEXT_WEEKLY", 
    "MAIN_ADDITIONALMISSION_TITLE_DAILY", 
    "MAIN_ADDITIONALMISSION_TITLE_WEEKLY", 
    "MAIN_ASSEMBLING_COMPONENT", 
    "MAIN_BANNER_TITLE", 
    "MAIN_CHAIN_ALL_NAME_ENUM", 
    "MAIN_CHAIN_ASSAULT_NAME", 
    "MAIN_CHAIN_SNIPER_NAME", 
    "MAIN_CHAIN_SUPPORT_NAME", 
    "MAIN_COMPLETE_BUTTON", 
    "MAIN_COMPLETE_DESCRIPTION_CAMPAIGNFINISHED", 
    "MAIN_COMPLETE_DESCRIPTION_NOTALLCOMPLETED", 
    "MAIN_COMPLETE_DESCRIPTION_NOTALLCOMPLETEDWITHHONOR", 
    "MAIN_COMPLETE_TITLE", 
    "MAIN_MENUITEM_STATE_ACTIVE", 
    "MAIN_MENUITEM_STATE_AVAILABLE", 
    "MAIN_MENUITEM_STATE_COMPLETED", 
    "MAIN_MENUITEM_STATE_COMPLETEDWITHHONORS", 
    "MAIN_MENUITEM_STATE_UNAVAILABLE", 
    "MAIN_MENUITEM_TOOLTIP_VIDEOINTRO", 
    "MAIN_MISSIONS_BUTTON_TOOLTIP_TOACTIVEMISSION", 
    "MAIN_MISSIONS_CARD_TOOLTIP_DONE", 
    "MAIN_MISSIONS_CARD_TOOLTIP_LOCKED", 
    "MAIN_MISSIONS_CATEGORY_DESCRIPTION", 
    "MAIN_MISSIONS_CATEGORY_VEHICLES_ASSAULT", 
    "MAIN_MISSIONS_CATEGORY_VEHICLES_SNIPER", 
    "MAIN_MISSIONS_CATEGORY_VEHICLES_SUPPORT", 
    "MAIN_MISSION_COUNTER", 
    "MAIN_MISSION_MISSION_QUEST_SEPARATOR", 
    "MAIN_MISSION_SUBTITLE", 
    "MAIN_MISSION_TEXT_ALERT", 
    "MAIN_MISSION_TEXT_COMPLETED", 
    "MAIN_OPERATION_BUTTON_AVAILABLE", 
    "MAIN_OPERATION_BUTTON_COMPLETED", 
    "MAIN_OPERATION_BUTTON_NEXTOPERATIONAVAILABLE", 
    "MAIN_OPERATION_BUTTON_PAUSED", 
    "MAIN_OPERATION_BUTTON_PRECEDINGOPERATIONNOTCOMPLETED", 
    "MAIN_OPERATION_STATUS_AVAILABLE", 
    "MAIN_OPERATION_STATUS_COMPLETED", 
    "MAIN_OPERATION_STATUS_NEXTOPERATIONAVAILABLE", 
    "MAIN_OPERATION_STATUS_PAUSED", 
    "MAIN_OPERATION_STATUS_PRECEDINGOPERATIONNOTCOMPLETED", 
    "MAIN_OPERATION_STATUS_REQUIRESVEHICLE", 
    "MAIN_OPERATION_STATUS_VEHICLEISINBATTLE", 
    "MAIN_PROGRESSION_BUTTON", 
    "MAIN_PROGRESSION_COUNTER_ZERO", 
    "MAIN_PROGRESSION_DETAILNUMBER", 
    "MAIN_PROGRESSION_DETAIL_STATUS_ACTIVE", 
    "MAIN_PROGRESSION_MOUNTBUTTON_ACTIVE", 
    "MAIN_PROGRESSION_MOUNTBUTTON_DISABLE", 
    "MAIN_PROGRESSION_REWARD_PREVIEWBUTTON", 
    "MAIN_PROGRESSION_REWARD_STATUS_INPROGRESS_CAMPAIGN", 
    "MAIN_PROGRESSION_REWARD_STATUS_INPROGRESS_OPERATION", 
    "MAIN_PROGRESSION_REWARD_STATUS_RECEIVED", 
    "MAIN_PROGRESSION_REWARD_TITLE_CAMPAIGN", 
    "MAIN_PROGRESSION_REWARD_TITLE_MAIN", 
    "MAIN_PROGRESSION_REWARD_TITLE_OPERATION", 
    "MAIN_PROGRESSION_TOOLTIP_DETAIL_NOTDONE", 
    "MAIN_PROGRESSION_TOOLTIP_REWARDS_CAMPAIGN", 
    "MAIN_PROGRESSION_TOOLTIP_REWARDS_MAIN", 
    "MAIN_PROGRESSION_TOOLTIP_REWARDS_OPERATION", 
    "MAIN_PROGRESSION_TOOLTIP_TOACTIVESTAGE", 
    "PLUGIN_POST_BATTLE_CONDITION", 
    "PLUGIN_POST_BATTLE_OPENBUTTON", 
    "PLUGIN_POST_BATTLE_QUESTSSEPARATOR", 
    "QUESTSTATUS_TOPLABELALREADYUSEDVEHICLE", 
    "QUESTSTATUS_TOPLABELCOMPLETED", 
    "QUESTSTATUS_TOPLABELCOMPLETEDFORBATTLE", 
    "REWARDS_ADDITIONAL", 
    "REWARDS_BUTTONS_CLOSE", 
    "REWARDS_BUTTONS_CONFIRM", 
    "REWARDS_BUTTONS_GOTOOPERATION", 
    "REWARDS_BUTTONS_GOTOVEHICLE", 
    "REWARDS_OPERATIONUNLOCKED", 
    "REWARDS_STYLE_3D", 
    "REWARDS_SUBTITLE_CAMPAIGNWITHHONORS", 
    "REWARDS_SUBTITLE_OPERATIONWITHHONORS", 
    "REWARDS_SUBTITLE_VEHICLEPART", 
    "REWARDS_TITLE_CAMPAIGNWITHHONORS", 
    "REWARDS_TITLE_OPERATION", 
    "REWARDS_TITLE_OPERATIONWITHHONORS", 
    "REWARDS_TITLE_VEHICLEPART", 
    "TOOLTIP_ASSEMBLING_VIEWANIMATION", 
    "TOOLTIP_ASSEMBLING_ZOOMOUT", 
    "TOOLTIP_MISSIONPROGRESS_COMPLETED", 
    "TOOLTIP_MISSIONPROGRESS_DESCRIPTION", 
    "TOOLTIP_MISSIONPROGRESS_FOOTER", 
    "TOOLTIP_MISSIONPROGRESS_TITLE", 
    "TOOLTIP_MISSIONPROGRESS_UNKNOWNVEHICLE", 
    "TOOLTIP_MISSIONSCATEGORY_DESCRIPTION_ASSAULT", 
    "TOOLTIP_MISSIONSCATEGORY_DESCRIPTION_SNIPER", 
    "TOOLTIP_MISSIONSCATEGORY_DESCRIPTION_SUPPORT", 
    "TOOLTIP_MISSIONSCATEGORY_FOOTER", 
    "TOOLTIP_MISSIONSCATEGORY_INNERBLOCK_DESCRIPTION_ASSAULT", 
    "TOOLTIP_MISSIONSCATEGORY_INNERBLOCK_DESCRIPTION_SNIPER", 
    "TOOLTIP_MISSIONSCATEGORY_INNERBLOCK_DESCRIPTION_SUPPORT", 
    "TOOLTIP_MISSIONSCATEGORY_INNERBLOCK_NOROLES", 
    "TOOLTIP_MISSIONSCATEGORY_INNERBLOCK_VEHICLESTYPES", 
    "TOOLTIP_MISSIONSCATEGORY_INNERBLOCK_WITHROLES", 
    "TOOLTIP_PERSONALMISSIONSPOINTS_FOOTER", 
    "TOOLTIP_PERSONALMISSIONSPOINTS_INNERBLOCK_BULLETITEM1", 
    "TOOLTIP_PERSONALMISSIONSPOINTS_INNERBLOCK_BULLETITEM2", 
    "TOOLTIP_PERSONALMISSIONSPOINTS_INNERBLOCK_DESCRIPTION", 
    "TOOLTIP_PERSONALMISSIONSPOINTS_INNERBLOCK_SUBTITLE", 
    "TOOLTIP_PERSONALMISSIONSPOINTS_INNERBLOCK_TITLE", 
    "TOOLTIP_PROGRESSION_DESCRIPTION", 
    "TOOLTIP_PROGRESSION_FOOTER", 
    "TOOLTIP_PROGRESSION_INNERBLOCK_BULLETITEM1", 
    "TOOLTIP_PROGRESSION_INNERBLOCK_BULLETITEM2", 
    "TOOLTIP_PROGRESSION_INNERBLOCK_TITLE", 
    "TOOLTIP_PROGRESSION_TITLE", 
    "TOOLTIP_UMG_CONDITIONS_ALLCOMPLETE_1", 
    "TOOLTIP_UMG_CONDITIONS_ALLCOMPLETE_2", 
    "TOOLTIP_UMG_CONDITIONS_ALLCOMPLETE_3", 
    "TOOLTIP_UMG_CONDITIONS_TITLE_ACTIVE", 
    "TOOLTIP_UMG_CONDITIONS_TITLE_COMPLETE", 
    "TOOLTIP_UMG_CONDITIONS_TITLE_IMPROVE", 
    "TOOLTIP_UMG_FOOTER_ACTIVE", 
    "TOOLTIP_UMG_FOOTER_IMPROVE", 
    "TOOLTIP_UMG_FOOTER_WARNING_BODY", 
    "TOOLTIP_UMG_FOOTER_WARNING_TITLE", 
    "chainNameByRole"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.PERSONAL_MISSIONS_30.chainNameByRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.PERSONAL_MISSIONS_30"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.PERSONAL_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CAN_SEND_INVITE_TO_ALLY", 
    "CAN_SEND_INVITE_TO_ENEMY", 
    "DEFAULT", 
    "IS_COLOR_BLIND", 
    "IS_VEHICLE_COUNTER_SHOWN", 
    "IS_VEHICLE_LEVEL_SHOWN", 
    "SHOW_ALLY_INVITES", 
    "SHOW_ENEMY_INVITES", 
    "SQUAD_RESTRICTIONS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl._createExchangeCtx

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleCtx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl._makePersonalStatusFromSettingsDiff

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (diff)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl._makePersonalStatusFromSettingsStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingsCore)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INVALIDATE_OP - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.PERSONAL_MISSIONS_30 - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.PERSONAL_MISSIONS_30 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.PERSONAL_MISSIONS_30.chainNameByRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.PERSONAL_STATUS - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **INHERITS** -> gui.Scaleform.daapi.view.meta.BattleStatisticDataControllerMeta.BattleStatisticDataControllerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onVOIPChannelStateToggled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__clearMissionConditionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.stopControl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._getArenaWinTextShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateUserTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__updateSquadRestrictions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__clearTeamOverrides (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateInvitationsStatuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__doFullQuestUIUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateUsersTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__getStatusData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__getTeamOverrides (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__setPersonalStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__canDisplayPMMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.startControl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._createExchangeCollector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onFullConditionsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onQuestProgressUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__updateQuestStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onHeaderProgressesUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__setArenaDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__updatePersonalPrebattleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.getStatsCollector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.getControllerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._createExchangeBroker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__isEnemyTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.MISSIONS_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl - **IMPORTS** -> gui.battle_control.arena_info.vos_collections (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setFragsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_addVehiclesInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateVehiclesStatsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updatePriorityChatCommandS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setUserTagsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateVehiclesInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.onRefreshComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setQuestsInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updatePlayerStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setQuestStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateQuestHeaderProgressS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateTriggeredChatCommandsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateUserTagsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_refreshS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateQuestProgressS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setArenaInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setVehiclesDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_resetFragsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateVehicleStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setPersonalStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateInvitationsStatusesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updatePersonalStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl - **IMPORTS** -> gui.battle_control.arena_info.team_overrides (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IVehiclesAndPersonalInvitationsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IVehiclesAndPersonalInvitationsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IPersonalInvitationsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IVehiclesAndPersonalInvitationsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IVehiclesAndPersonalInvitationsController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)