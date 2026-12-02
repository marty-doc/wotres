# gui.battle_results.presenters.packers.team.team_stats_packer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.presenters.packers.team.team_stats_packer
- **Objects:** 93
- **Updated:** 2026-12-02 11:04:36

## Objects

### gui.battle_results.presenters.packers.team.team_stats_packer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/presenters/packers/team/team_stats_packer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "IBattleResultsPacker", 
    "PlayerInfo", 
    "PlayerModel", 
    "PostbattleAchievementModel", 
    "SortingOrder", 
    "Statistics", 
    "TeamAchievementsPacker", 
    "TeamStats", 
    "TeamStatsColumnTypes", 
    "TeamStatsModel", 
    "VEHICLE_TAGS", 
    "_CAPS", 
    "_VehicleTags", 
    "collectBattleResultsStatsSorting", 
    "fillVehicleModel", 
    "fillViewModelsArray", 
    "getTeamPlayerAchievements", 
    "stored_sorting", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker.updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_packAccountInfo", 
    "packModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo._packAccountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "efficiencyValues", 
    "getDatabaseID", 
    "getDetailedStatistics", 
    "getDetailedStatisticsType", 
    "getEfficiencyValuesType", 
    "getIsPersonal", 
    "getPlayerIndex", 
    "getSquadIndex", 
    "getUserNamesType", 
    "getUserStatusType", 
    "getVehicleType", 
    "setDatabaseID", 
    "setDetailedStatistics", 
    "setIsPersonal", 
    "setPlayerIndex", 
    "setSquadIndex", 
    "userNames", 
    "userStatus", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.efficiencyValues

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getDetailedStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getDetailedStatisticsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getEfficiencyValuesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getIsPersonal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getPlayerIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getSquadIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getUserNamesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getUserStatusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setDetailedStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setIsPersonal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setPlayerIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setSquadIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.userNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.userStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ACHIEVEMENT_LEFT_BLOCK", 
    "ACHIEVEMENT_RIGHT_BLOCK", 
    "MARK_OF_MASTERY", 
    "MARK_ON_GUN", 
    "_initialize", 
    "getGroupID", 
    "getIconName", 
    "getIsEpic", 
    "getName", 
    "getTooltipArgs", 
    "getTooltipId", 
    "setGroupID", 
    "setIconName", 
    "setIsEpic", 
    "setName", 
    "setTooltipArgs", 
    "setTooltipId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getIsEpic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setIsEpic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.team.team_stats_packer.SortingOrder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ASC", 
    "DESC", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.SortingOrder._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.SortingOrder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.Statistics

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_STATS_PARAMETERS", 
    "_Statistics__ALL_PARAMETERS", 
    "_Statistics__packDetails", 
    "_Statistics__packParameter", 
    "_Statistics__packValue", 
    "_getAllParameters", 
    "_packParamLabel", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IStatisticsPacker"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._Statistics__packDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, detailsModel, paramType, info, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.Statistics"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._Statistics__packParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, paramSettings, info, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.Statistics"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._Statistics__packValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.Statistics"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._getAllParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.Statistics"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._packParamLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, paramSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.Statistics"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.Statistics.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, info, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.Statistics"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TeamAchievementsPacker__setAchievementsResults", 
    "packModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker._TeamAchievementsPacker__setAchievementsResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, achievement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, playerAchievementsModel, summarizeInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_PLAYER_INFO_PACKER", 
    "_PLAYER_MODEL_CLS", 
    "_SORTING_PRIORITIES", 
    "_STATS_PACKER", 
    "_STATS_VALUES_COLUMNS", 
    "_getAlternativeSortingParams", 
    "_packEfficiency", 
    "_packShownColumns", 
    "_packSortingParams", 
    "_packTeam", 
    "packModel", 
    "packPlayer"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._PLAYER_INFO_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._PLAYER_MODEL_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._STATS_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._getAlternativeSortingParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._packEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, efficiencyModel, summarizeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._packShownColumns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, columnsModel, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._packSortingParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._packTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, teamModel, teamData, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats.packPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, playerModel, summarizeInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsColumnTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DAMAGE", 
    "FRAG", 
    "PLAYER", 
    "SQUAD", 
    "VEHICLE", 
    "XP", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsColumnTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsColumnTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getAllies", 
    "getAlliesType", 
    "getEnemies", 
    "getEnemiesType", 
    "getShownValueColumns", 
    "getShownValueColumnsType", 
    "getSortingColumn", 
    "getSortingOrder", 
    "onStatsSorted", 
    "setAllies", 
    "setEnemies", 
    "setShownValueColumns", 
    "setSortingColumn", 
    "setSortingOrder"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getAllies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getAlliesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getEnemies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getEnemiesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getShownValueColumns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getShownValueColumnsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getSortingColumn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getSortingOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setAllies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setEnemies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setShownValueColumns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setSortingColumn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setSortingOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.VEHICLE_TAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.presenters.packers.team.team_stats_packer._CAPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 195, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.collectBattleResultsStatsSorting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.team.team_stats_packer.fillVehicleModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.presenters.packers.team.team_stats_packer.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.presenters.packers.team.team_stats_packer.getTeamPlayerAchievements

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player, reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- gui.battle_results.presenters.packers.team.team_stats_packer.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.Statistics - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IStatisticsPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.Statistics - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.Statistics.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.Statistics - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._Statistics__packValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.Statistics - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._getAllParameters (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.Statistics - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._Statistics__packDetails (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.Statistics - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._packParamLabel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.Statistics - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._Statistics__packParameter (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsColumnTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsColumnTypes - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsColumnTypes._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._packSortingParams (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._PLAYER_INFO_PACKER (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._getAlternativeSortingParams (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats.packPlayer (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._packTeam (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._STATS_PACKER (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._PLAYER_MODEL_CLS (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._packEfficiency (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._packShownColumns (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setAllies (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getShownValueColumns (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getSortingOrder (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getEnemiesType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setSortingColumn (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getShownValueColumnsType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setShownValueColumns (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getAlliesType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setEnemies (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setSortingOrder (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getSortingColumn (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getEnemies (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getAllies (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer - **IMPORTS** -> gui.battle_results.stored_sorting (Runtime module namespace reference)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo._packAccountInfo (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker.updateModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.SortingOrder - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.SortingOrder - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.SortingOrder._member_type_ (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker._TeamAchievementsPacker__setAchievementsResults (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer._CAPS - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.init (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer._CAPS - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.checkAny (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer._CAPS - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.get (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer._CAPS - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.check (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer._CAPS - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.checkAll (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setTooltipArgs (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setIconName (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setName (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getTooltipId (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setGroupID (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getIconName (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getName (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getTooltipArgs (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getIsEpic (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getGroupID (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setTooltipId (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setIsEpic (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.userNames (Runtime property descriptor)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getSquadIndex (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getUserStatusType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.vehicle (Runtime property descriptor)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getDetailedStatisticsType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setSquadIndex (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getDatabaseID (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setIsPersonal (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getDetailedStatistics (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getIsPersonal (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getPlayerIndex (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setDetailedStatistics (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setDatabaseID (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getUserNamesType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.userStatus (Runtime property descriptor)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getEfficiencyValuesType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setPlayerIndex (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getVehicleType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.efficiencyValues (Runtime property descriptor)