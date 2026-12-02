# comp7_light.gui.impl.lobby.battle_results.comp7_light_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.battle_results.comp7_light_packers
- **Objects:** 59
- **Updated:** 2026-12-02 10:58:41

## Objects

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/comp7_light_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountInfo", 
    "COMP7_LIGHT_PARAMETERS_UPDATE", 
    "Comp7LightColumnType", 
    "Comp7LightPlayerInfo", 
    "Comp7LightPlayerModel", 
    "Comp7LightStatistics", 
    "Comp7LightStatsEfficiencyModel", 
    "Comp7LightTeamEfficiency", 
    "Comp7LightUserStatus", 
    "PlayerInfo", 
    "REGULAR_PARAMETERS", 
    "SortingOrder", 
    "Statistics", 
    "TeamAchievementsPacker", 
    "TeamStats", 
    "UserStatus", 
    "absolute_import", 
    "collectBattleResultsStatsSorting", 
    "deepcopy", 
    "detailed_stats_model", 
    "stored_sorting", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo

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

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo._packBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, badgeInfo, suffixBadge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo._packNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, playerInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightColumnType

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
    "PRESTIGEPOINTS", 
    "SQUAD", 
    "VEHICLE", 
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

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightColumnType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightColumnType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo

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

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo._packAccountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "NO_PLATOON_SQUAD_INDEX", 
    "SUPER_PLATOON_SQUAD_INDEX", 
    "_initialize", 
    "efficiencyValues", 
    "getEfficiencyValuesType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.random.random_player_model.RandomPlayerModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel.efficiencyValues

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel.getEfficiencyValuesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatistics

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Comp7LightStatistics__ALL_PARAMETERS", 
    "_STATS_PARAMETERS", 
    "_getAllParameters"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.team.statistics_packer.Statistics"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatistics._getAllParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatistics"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getPrestigePoints", 
    "setPrestigePoints"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.stats_efficiency_model.StatsEfficiencyModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel.getPrestigePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel.setPrestigePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_PLAYER_INFO_PACKER", 
    "_PLAYER_MODEL_CLS", 
    "_STATS_PACKER", 
    "_packEfficiency", 
    "_packSortingParams", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency._PLAYER_INFO_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency._PLAYER_MODEL_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency._STATS_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency._packEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, efficiencyModel, summarizeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency._packSortingParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightUserStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_USER_INFO_PACKER"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.user_info.UserStatus"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightUserStatus._USER_INFO_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightUserStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo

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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo._packAccountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.SortingOrder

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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.SortingOrder._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.SortingOrder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics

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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._Statistics__packDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, detailsModel, paramType, info, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._Statistics__packParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, paramSettings, info, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._Statistics__packValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._getAllParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._packParamLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, paramSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, info, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker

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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker._TeamAchievementsPacker__setAchievementsResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, achievement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, playerAchievementsModel, summarizeInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats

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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._PLAYER_INFO_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._PLAYER_MODEL_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._STATS_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._getAlternativeSortingParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._packEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, efficiencyModel, summarizeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._packShownColumns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, columnsModel, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._packSortingParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._packTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, teamModel, teamData, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats.packPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, playerModel, summarizeInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.UserStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_USER_INFO_PACKER", 
    "packUserStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.UserStatus._USER_INFO_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.UserStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.UserStatus.packUserStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.UserStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.collectBattleResultsStatsSorting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IStatisticsPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics.packModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._Statistics__packValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._getAllParameters (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._Statistics__packDetails (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._packParamLabel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._Statistics__packParameter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightColumnType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightColumnType - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightColumnType._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo - **INHERITS** -> gui.battle_results.presenters.packers.user_info.PlayerInfo (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo._packAccountInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo.packModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo - **INHERITS** -> gui.battle_results.presenters.packers.user_info.UserNames (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo._packNames (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo._packBadges (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker._TeamAchievementsPacker__setAchievementsResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker.packModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers - **IMPORTS** -> comp7_light.gui.impl.gen.view_models.views.lobby.battle_results.comp7_light_detailed_stats_parameter_model (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency - **INHERITS** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency._packSortingParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency._PLAYER_INFO_PACKER (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency._STATS_PACKER (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency._PLAYER_MODEL_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency.packModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency._packEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._packSortingParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._PLAYER_INFO_PACKER (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._getAlternativeSortingParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats.packModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats.packPlayer (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._packTeam (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._STATS_PACKER (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._PLAYER_MODEL_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._packEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._packShownColumns (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatistics - **INHERITS** -> gui.battle_results.presenters.packers.team.statistics_packer.Statistics (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatistics - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatistics._getAllParameters (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo._packAccountInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo.packModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_results.random.random_player_model.RandomPlayerModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel.getEfficiencyValuesType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel.efficiencyValues (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.SortingOrder - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.SortingOrder - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.SortingOrder._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.UserStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.UserStatus - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.UserStatus._USER_INFO_PACKER (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.UserStatus - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.UserStatus.packUserStatus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_results.stats_efficiency_model.StatsEfficiencyModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel.getPrestigePoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel.setPrestigePoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers - **IMPORTS** -> gui.battle_results.stored_sorting (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightUserStatus - **INHERITS** -> gui.battle_results.presenters.packers.user_info.UserStatus (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightUserStatus - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightUserStatus._USER_INFO_PACKER (Runtime class dictionary)