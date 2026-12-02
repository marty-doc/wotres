# frontline.gui.frontline_presenters_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.frontline_presenters_packers
- **Objects:** 114
- **Updated:** 2026-12-02 10:59:08

## Objects

### frontline.gui.frontline_presenters_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/frontline_presenters_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "AccountInfo", 
    "AchievementModel", 
    "DetailedStatsParameterModel", 
    "EPIC_BATTLE_TEAM_ID", 
    "FrontlineColumnType", 
    "FrontlineParamType", 
    "FrontlinePlayerInfo", 
    "FrontlineTeamAchievementsPacker", 
    "FrontlineTeamEfficiency", 
    "PlayerInfo", 
    "PlayerModel", 
    "R", 
    "SortingOrder", 
    "Statistics", 
    "TOOLTIPS_CONSTANTS", 
    "TeamStats", 
    "VEHICLE_TAGS", 
    "ValueType", 
    "VehicleStatsModel", 
    "absolute_import", 
    "collectBattleResultsStatsSorting", 
    "fillVehicleModel", 
    "fillViewModelsArray", 
    "getAchievementResultsModel", 
    "getRankAchievementResultsModel", 
    "getTeamPlayerAchievements", 
    "json", 
    "stored_sorting", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.AccountInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_packBadges", 
    "_packNames"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.user_info.UserNames"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.AccountInfo._packBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, badgeInfo, suffixBadge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.AccountInfo"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.AccountInfo._packNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, playerInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.AccountInfo"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.AchievementModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACHIEVEMENT_LEFT_BLOCK", 
    "ACHIEVEMENT_RIGHT_BLOCK", 
    "RANK", 
    "_initialize", 
    "getGroupID", 
    "getIconName", 
    "getName", 
    "getTooltipArgs", 
    "getTooltipId", 
    "setGroupID", 
    "setIconName", 
    "setName", 
    "setTooltipArgs", 
    "setTooltipId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.AchievementModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.AchievementModel.getGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.AchievementModel.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.AchievementModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.AchievementModel.getTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.AchievementModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.AchievementModel.setGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.AchievementModel.setIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.AchievementModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.AchievementModel.setTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.AchievementModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getDetails", 
    "getDetailsType", 
    "setDetails"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.simple_stats_parameter_model.SimpleStatsParameterModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel.getDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel.getDetailsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel.setDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.EPIC_BATTLE_TEAM_ID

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

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.frontline_presenters_packers.FrontlineColumnType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "DAMAGE", 
    "FRAG", 
    "MEDAL", 
    "PLAYER", 
    "RANK", 
    "RESPAWNS", 
    "SQUAD", 
    "XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.FrontlineColumnType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlineColumnType"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.FrontlineParamType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ATKOBJECTIVES", 
    "DEFOBJECTIVES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.FrontlineParamType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlineParamType"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo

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
    "gui.battle_results.presenters.packers.user_info.PlayerInfo"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo._packAccountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.FrontlineTeamAchievementsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.FrontlineTeamAchievementsPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, playerAchievementsModel, summarizeInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlineTeamAchievementsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_PLAYER_INFO_PACKER", 
    "_PLAYER_MODEL_CLS", 
    "_packSortingParams", 
    "getAdditionalStatModel", 
    "packModel", 
    "packPlayer", 
    "packVehStatistics"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency._PLAYER_INFO_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency._PLAYER_MODEL_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency._packSortingParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency.getAdditionalStatModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isTeamAttacker, key, val1, val2)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency.packPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, playerModel, summarizeInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency.packVehStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, playerModel, summarizeInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency"
}

**Additional Topics:** Statistics and Analytics, User Interface

### frontline.gui.frontline_presenters_packers.PlayerInfo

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

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.PlayerInfo._packAccountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerInfo"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.PlayerInfo.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerInfo"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_initialize", 
    "efficiencyValues", 
    "getAchievements", 
    "getAchievementsType", 
    "getDatabaseID", 
    "getEfficiencyValuesType", 
    "getIsPersonal", 
    "getPlayerIndex", 
    "getPrebattleID", 
    "getRank", 
    "getRespawns", 
    "getSquadIndex", 
    "getUserNamesType", 
    "getVehiclesStats", 
    "getVehiclesStatsType", 
    "setAchievements", 
    "setDatabaseID", 
    "setIsPersonal", 
    "setPlayerIndex", 
    "setPrebattleID", 
    "setRank", 
    "setRespawns", 
    "setSquadIndex", 
    "setVehiclesStats", 
    "userNames"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.efficiencyValues

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.PlayerModel.getAchievementsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.PlayerModel.getDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.getEfficiencyValuesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.getIsPersonal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.getPlayerIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.getPrebattleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.getRespawns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.getSquadIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.getUserNamesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.getVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.frontline_presenters_packers.PlayerModel.getVehiclesStatsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.frontline_presenters_packers.PlayerModel.setAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.PlayerModel.setDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.setIsPersonal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.setPlayerIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.setPrebattleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.setRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.setRespawns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.setSquadIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.PlayerModel.setVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.frontline_presenters_packers.PlayerModel.userNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### frontline.gui.frontline_presenters_packers.SortingOrder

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

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.SortingOrder._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.SortingOrder"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.Statistics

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

**Additional Topics:** Statistics and Analytics, User Interface

### frontline.gui.frontline_presenters_packers.Statistics._Statistics__packDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, detailsModel, paramType, info, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.Statistics"
}

**Additional Topics:** Statistics and Analytics, User Interface

### frontline.gui.frontline_presenters_packers.Statistics._Statistics__packParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, paramSettings, info, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.Statistics"
}

**Additional Topics:** Statistics and Analytics, User Interface

### frontline.gui.frontline_presenters_packers.Statistics._Statistics__packValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.Statistics"
}

**Additional Topics:** Statistics and Analytics, User Interface

### frontline.gui.frontline_presenters_packers.Statistics._getAllParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.Statistics"
}

**Additional Topics:** Statistics and Analytics, User Interface

### frontline.gui.frontline_presenters_packers.Statistics._packParamLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, paramSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.Statistics"
}

**Additional Topics:** Statistics and Analytics, User Interface

### frontline.gui.frontline_presenters_packers.Statistics.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, info, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.Statistics"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.TeamStats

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

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.TeamStats._PLAYER_INFO_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.TeamStats"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.TeamStats._PLAYER_MODEL_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.TeamStats"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.TeamStats._STATS_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.TeamStats"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.TeamStats._getAlternativeSortingParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.TeamStats"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.TeamStats._packEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, efficiencyModel, summarizeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.TeamStats"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.TeamStats._packShownColumns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, columnsModel, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.TeamStats"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.TeamStats._packSortingParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.TeamStats"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.TeamStats._packTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, teamModel, teamData, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.TeamStats"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.TeamStats.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.TeamStats"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.frontline_presenters_packers.TeamStats.packPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, playerModel, summarizeInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.TeamStats"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.VEHICLE_TAGS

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

**Additional Topics:** User Interface, Vehicles

### frontline.gui.frontline_presenters_packers.ValueType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "FLOAT", 
    "INTEGER", 
    "TIME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_presenters_packers.ValueType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.ValueType"
}

**Additional Topics:** User Interface, Localization and Text

### frontline.gui.frontline_presenters_packers.VehicleStatsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getDetailedStatistics", 
    "getDetailedStatisticsType", 
    "getIsGeneralInfo", 
    "getObjectivesDestroyed", 
    "getObjectivesReached", 
    "getVehicleType", 
    "getZoneCaptured", 
    "setDetailedStatistics", 
    "setIsGeneralInfo", 
    "setObjectivesDestroyed", 
    "setObjectivesReached", 
    "setZoneCaptured", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.frontline_presenters_packers.VehicleStatsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.getDetailedStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.getDetailedStatisticsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.getIsGeneralInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.getObjectivesDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, User Interface, Missions and Objectives

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.getObjectivesReached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Vehicles

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.getZoneCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Maps and Environment, Vehicles

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.setDetailedStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.setIsGeneralInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.setObjectivesDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, User Interface, Missions and Objectives

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.setObjectivesReached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Vehicles

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.setZoneCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Maps and Environment, Vehicles

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.frontline_presenters_packers.collectBattleResultsStatsSorting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.frontline_presenters_packers.fillVehicleModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.frontline_presenters_packers.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### frontline.gui.frontline_presenters_packers.getAchievementResultsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievement)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.getRankAchievementResultsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (playerRank)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.frontline_presenters_packers.getTeamPlayerAchievements

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player, reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- frontline.gui.frontline_presenters_packers.VehicleStatsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.VehicleStatsModel.getObjectivesDestroyed (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.VehicleStatsModel.getDetailedStatisticsType (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.VehicleStatsModel.setObjectivesDestroyed (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.VehicleStatsModel.getDetailedStatistics (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.VehicleStatsModel.getZoneCaptured (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.VehicleStatsModel.setDetailedStatistics (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.VehicleStatsModel.setObjectivesReached (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.VehicleStatsModel.setZoneCaptured (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.VehicleStatsModel.getIsGeneralInfo (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.VehicleStatsModel.setIsGeneralInfo (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel - **DECLARES_PROPERTY** -> frontline.gui.frontline_presenters_packers.VehicleStatsModel.vehicle (Runtime property descriptor)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.VehicleStatsModel.getVehicleType (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.VehicleStatsModel._initialize (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.VehicleStatsModel.getObjectivesReached (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.Statistics - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IStatisticsPacker (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.Statistics - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.Statistics.packModel (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.Statistics - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.Statistics._Statistics__packValue (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.Statistics - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.Statistics._getAllParameters (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.Statistics - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.Statistics._Statistics__packDetails (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.Statistics - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.Statistics._packParamLabel (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.Statistics - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.Statistics._Statistics__packParameter (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.FrontlineColumnType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.FrontlineColumnType - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.FrontlineColumnType._member_type_ (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers - **IMPORTS** -> gui.battle_results.stored_sorting (Runtime module namespace reference)
- frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_results.simple_stats_parameter_model.SimpleStatsParameterModel (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel.getDetailsType (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel.getDetails (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel.setDetails (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel._initialize (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AccountInfo - **INHERITS** -> gui.battle_results.presenters.packers.user_info.UserNames (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.AccountInfo - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.AccountInfo._packNames (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AccountInfo - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.AccountInfo._packBadges (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.EPIC_BATTLE_TEAM_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency - **INHERITS** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency._packSortingParams (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency._PLAYER_INFO_PACKER (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency.packModel (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency.packPlayer (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency.packVehStatistics (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency.getAdditionalStatModel (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency._PLAYER_MODEL_CLS (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TeamStats - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.TeamStats - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.TeamStats._packSortingParams (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TeamStats - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.TeamStats._PLAYER_INFO_PACKER (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TeamStats - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.TeamStats._getAlternativeSortingParams (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TeamStats - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.TeamStats.packModel (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TeamStats - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.TeamStats.packPlayer (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TeamStats - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.TeamStats._packTeam (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TeamStats - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.TeamStats._STATS_PACKER (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TeamStats - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.TeamStats._PLAYER_MODEL_CLS (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TeamStats - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.TeamStats._packEfficiency (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TeamStats - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.TeamStats._packShownColumns (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.AchievementModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.AchievementModel.getTooltipId (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.AchievementModel.setTooltipArgs (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.AchievementModel.setIconName (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.AchievementModel.setName (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.AchievementModel.setGroupID (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.AchievementModel.getIconName (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.AchievementModel.setTooltipId (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.AchievementModel.getTooltipArgs (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.AchievementModel.getName (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.AchievementModel.getGroupID (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.AchievementModel._initialize (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlineParamType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.FrontlineParamType - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.FrontlineParamType._member_type_ (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo - **INHERITS** -> gui.battle_results.presenters.packers.user_info.PlayerInfo (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo._packAccountInfo (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo.packModel (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlineTeamAchievementsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.FrontlineTeamAchievementsPacker - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.FrontlineTeamAchievementsPacker.packModel (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.PlayerInfo - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerInfo._packAccountInfo (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerInfo - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerInfo.packModel (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.SortingOrder - **INHERITS** -> enum.Enum (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.SortingOrder - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.SortingOrder._member_type_ (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers - **IMPORTS** -> json (Runtime module namespace reference)
- frontline.gui.frontline_presenters_packers.PlayerModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_PROPERTY** -> frontline.gui.frontline_presenters_packers.PlayerModel.userNames (Runtime property descriptor)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.getSquadIndex (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.getVehiclesStatsType (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.setPrebattleID (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.setSquadIndex (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.getPrebattleID (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.getDatabaseID (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.getAchievementsType (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.setIsPersonal (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.getAchievements (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.setRespawns (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.getIsPersonal (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.getPlayerIndex (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.getVehiclesStats (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.setDatabaseID (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.getUserNamesType (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.setVehiclesStats (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel._initialize (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.setRank (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.getRank (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.setAchievements (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.getEfficiencyValuesType (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.setPlayerIndex (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.PlayerModel.getRespawns (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel - **DECLARES_PROPERTY** -> frontline.gui.frontline_presenters_packers.PlayerModel.efficiencyValues (Runtime property descriptor)
- frontline.gui.frontline_presenters_packers - **IMPORTS** -> typing (Runtime module namespace reference)
- frontline.gui.frontline_presenters_packers.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.ValueType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.ValueType - **DECLARES_METHOD** -> frontline.gui.frontline_presenters_packers.ValueType._member_type_ (Runtime class dictionary)