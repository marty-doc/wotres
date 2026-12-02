# gui.impl.lobby.battle_results.random_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.random_packers
- **Objects:** 50
- **Updated:** 2026-12-02 11:10:53

## Objects

### gui.impl.lobby.battle_results.random_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/random_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AccountInfo", 
    "PlayerInfo", 
    "RandomColumnType", 
    "RandomPlayerInfo", 
    "RandomPlayerModel", 
    "RandomTeamEfficiency", 
    "RandomUserStatus", 
    "SortingOrder", 
    "TeamAchievementsPacker", 
    "TeamStats", 
    "UserStatus", 
    "collectBattleResultsStatsSorting", 
    "stored_sorting", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.AccountInfo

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

### gui.impl.lobby.battle_results.random_packers.AccountInfo._packBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, badgeInfo, suffixBadge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.AccountInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.AccountInfo._packNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, playerInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.AccountInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.PlayerInfo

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

### gui.impl.lobby.battle_results.random_packers.PlayerInfo._packAccountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.PlayerInfo.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.PlayerInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.RandomColumnType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DAMAGE", 
    "FRAG", 
    "MEDAL", 
    "PLAYER", 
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

### gui.impl.lobby.battle_results.random_packers.RandomColumnType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomColumnType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo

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

### gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo._packAccountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getAchievements", 
    "getAchievementsType", 
    "getPrebattleID", 
    "getUserNamesType", 
    "getUserStatusType", 
    "setAchievements", 
    "setPrebattleID", 
    "userNames", 
    "userStatus"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.player_model.PlayerModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getAchievementsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getPrebattleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getUserNamesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getUserStatusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.setAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.setPrebattleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.userNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.userStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PLAYER_INFO_PACKER", 
    "_PLAYER_MODEL_CLS", 
    "_packSortingParams", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency._PLAYER_INFO_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency._PLAYER_MODEL_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency._packSortingParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.RandomUserStatus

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

### gui.impl.lobby.battle_results.random_packers.RandomUserStatus._USER_INFO_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomUserStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.SortingOrder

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

### gui.impl.lobby.battle_results.random_packers.SortingOrder._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.SortingOrder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker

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

### gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker._TeamAchievementsPacker__setAchievementsResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, achievement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, playerAchievementsModel, summarizeInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.random_packers.TeamStats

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

### gui.impl.lobby.battle_results.random_packers.TeamStats._PLAYER_INFO_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.TeamStats._PLAYER_MODEL_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamStats"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.TeamStats._STATS_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.TeamStats._getAlternativeSortingParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.TeamStats._packEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, efficiencyModel, summarizeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.TeamStats._packShownColumns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, columnsModel, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.TeamStats._packSortingParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.TeamStats._packTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, teamModel, teamData, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.TeamStats.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamStats"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.TeamStats.packPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, playerModel, summarizeInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.UserStatus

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

### gui.impl.lobby.battle_results.random_packers.UserStatus._USER_INFO_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.UserStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.UserStatus.packUserStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.UserStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.random_packers.collectBattleResultsStatsSorting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_results.player_model.PlayerModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.userNames (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.setAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getUserNamesType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.RandomPlayerModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.setPrebattleID (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.userStatus (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getPrebattleID (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getAchievementsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getUserStatusType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamStats - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.TeamStats - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.TeamStats._packSortingParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamStats - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.TeamStats._PLAYER_INFO_PACKER (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamStats - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.TeamStats._getAlternativeSortingParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamStats - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.TeamStats.packModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamStats - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.TeamStats.packPlayer (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamStats - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.TeamStats._packTeam (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamStats - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.TeamStats._STATS_PACKER (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamStats - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.TeamStats._PLAYER_MODEL_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamStats - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.TeamStats._packEfficiency (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamStats - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.TeamStats._packShownColumns (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo - **INHERITS** -> gui.battle_results.presenters.packers.user_info.PlayerInfo (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo._packAccountInfo (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo.packModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers - **IMPORTS** -> gui.battle_results.stored_sorting (Runtime module namespace reference)
- gui.impl.lobby.battle_results.random_packers.PlayerInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.PlayerInfo - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.PlayerInfo._packAccountInfo (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.PlayerInfo - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.PlayerInfo.packModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.UserStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.UserStatus - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.UserStatus._USER_INFO_PACKER (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.UserStatus - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.UserStatus.packUserStatus (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.SortingOrder - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.SortingOrder - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.SortingOrder._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.AccountInfo - **INHERITS** -> gui.battle_results.presenters.packers.user_info.UserNames (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.AccountInfo - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.AccountInfo._packNames (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.AccountInfo - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.AccountInfo._packBadges (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker._TeamAchievementsPacker__setAchievementsResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker.packModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomColumnType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.RandomColumnType - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.RandomColumnType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.battle_results.random_packers.RandomUserStatus - **INHERITS** -> gui.battle_results.presenters.packers.user_info.UserStatus (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.RandomUserStatus - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.RandomUserStatus._USER_INFO_PACKER (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency - **INHERITS** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency._packSortingParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency._PLAYER_INFO_PACKER (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency._PLAYER_MODEL_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency.packModel (Runtime class dictionary)