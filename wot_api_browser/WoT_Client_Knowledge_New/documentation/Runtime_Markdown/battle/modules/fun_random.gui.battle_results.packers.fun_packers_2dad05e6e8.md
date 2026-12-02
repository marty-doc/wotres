# fun_random.gui.battle_results.packers.fun_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/fun_random.gui.battle_results.packers.fun_packers
- **Objects:** 134
- **Updated:** 2026-12-02 10:59:21

## Objects

### fun_random.gui.battle_results.packers.fun_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "BattleInfo", 
    "EfficiencyParamConstants", 
    "FunAssetPacksMixin", 
    "FunBattleType", 
    "FunEfficiencyParameterCount", 
    "FunPlayerModel", 
    "FunRandomBattleInfo", 
    "FunRandomPersonalEfficiency", 
    "FunRandomPersonalRewards", 
    "FunRandomPremiumPlus", 
    "FunRandomRewardItemModel", 
    "FunRandomTeamStats", 
    "FunRewardTypes", 
    "FunStatsEfficiencyModel", 
    "FunStatsEfficiencyParamModel", 
    "FunSubModesWatcher", 
    "ManageableXpMultiplier", 
    "PersonalEfficiency", 
    "PersonalRewards", 
    "SortingOrder", 
    "StatsValueType", 
    "TeamStats", 
    "TeamStatsColumnTypes", 
    "VEHICLE_CLASS_NAME", 
    "absolute_import", 
    "getEventID", 
    "getLeftAdditionalBonus", 
    "getTotalCreditsToShow", 
    "getTotalCrystalsToShow", 
    "getTotalFreeXPToShow", 
    "getTotalGoldToShow", 
    "getTotalTMenXPToShow", 
    "getTotalXPToShow", 
    "isAdditionalXpBonusAvailable", 
    "isCreditsShown", 
    "isCrystalShown", 
    "isFreeXpShown", 
    "isFunAddXpBonusStatusAcceptable", 
    "isGoldShown", 
    "isTmenXpShown", 
    "isXpShown", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.BattleInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getFinishReasonResource", 
    "_getWinStatus", 
    "_packTeamResult", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.BattleInfo._getFinishReasonResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reusable, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.BattleInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.battle_results.packers.fun_packers.BattleInfo._getWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reusable, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.BattleInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.BattleInfo._packTeamResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, reusable, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.BattleInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.BattleInfo.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.BattleInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.EfficiencyParamConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CAPTURE_POINTS", 
    "DAMAGE_ASSISTED", 
    "DAMAGE_BLOCKED_BY_ARMOR", 
    "DAMAGE_DEALT", 
    "DROPPED_CAPTURE_POINTS", 
    "KILLS", 
    "SPOTTED", 
    "STUN", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.EfficiencyParamConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.EfficiencyParamConstants"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunBattleType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "RACE", 
    "STANDARD", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunBattleType._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunBattleType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunEfficiencyParameterCount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "MAX", 
    "MIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel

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

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.efficiencyValues

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getDetailedStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getDetailedStatisticsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getEfficiencyValuesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getIsPersonal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getPlayerIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getSquadIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getUserNamesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getUserStatusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setDetailedStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setIsPersonal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setPlayerIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setSquadIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.userNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.userStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.battle_results.packers.fun_packers.FunRandomBattleInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_BATTLE_TYPE", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.battle_info.BattleInfo", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunRandomBattleInfo.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomBattleInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalEfficiency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_DEFAULT_PARAMS", 
    "_PARAMETERS", 
    "_getParameterList"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalEfficiency._getParameterList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalEfficiency"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalRewards

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_AVAILABLE_REWARDS", 
    "_ITEM_MODEL_CLS", 
    "_REWARDS_TO_CONDITION_MAP", 
    "_REWARD_GETTERS"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.personal_rewards.PersonalRewards"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalRewards._ITEM_MODEL_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalRewards"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getXpAdditionalBonusStatus", 
    "_updateLeftCount"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus._getXpAdditionalBonusStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, arenaUniqueID, reusable, hasPremiumPlus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus._updateLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, wasPremiumPlusInBattle, hasPremiumPlus, hasWotPlus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### fun_random.gui.battle_results.packers.fun_packers.FunRandomRewardItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.reward_item_model.RewardItemModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_packers.FunRandomRewardItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomRewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PLAYER_MODEL_CLS", 
    "_SORTING_PRIORITIES", 
    "_STATS_EFFICIENCY", 
    "_packEfficiency"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats._PLAYER_MODEL_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats._packEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, efficiencyModel, summarizeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunRewardTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTALS", 
    "FREE_XP", 
    "GOLD", 
    "TANKMEN_XP", 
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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_packers.FunRewardTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRewardTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getParameters", 
    "getParametersType", 
    "setParameters"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel.getParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel.getParametersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel.setParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getParamValueType", 
    "getValue", 
    "setParamValueType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.getParamValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.setParamValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ManageableXpMultiplier__itemsCache", 
    "_ManageableXpMultiplier__lobbyContext", 
    "_ManageableXpMultiplier__wotPlusController", 
    "_getXpAdditionalBonusStatus", 
    "_updateLeftCount", 
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier._getXpAdditionalBonusStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, arenaUniqueID, reusable, hasPremiumPlus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier._updateLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, wasPremiumPlusInBattle, hasPremiumPlus, hasWotPlus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier.updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_DEFAULT_PARAMS", 
    "_EFFICIENCY_ITEM_MODEL_CLS", 
    "_PARAMETERS", 
    "_VALUE_EXTRACTORS", 
    "_VALUE_TYPES", 
    "_createParameterModel", 
    "_getParameterList", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency._EFFICIENCY_ITEM_MODEL_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency._createParameterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, parameter, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency._getParameterList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.PersonalRewards

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_AVAILABLE_REWARDS", 
    "_ITEM_MODEL_CLS", 
    "_REWARDS_TO_CONDITION_MAP", 
    "_REWARD_GETTERS", 
    "_getAllRewardValues", 
    "_getShownRewards", 
    "_hasFines", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_packers.PersonalRewards._ITEM_MODEL_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalRewards"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_packers.PersonalRewards._getAllRewardValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalRewards"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_packers.PersonalRewards._getShownRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalRewards"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_packers.PersonalRewards._hasFines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalRewards"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_packers.PersonalRewards.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalRewards"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_packers.SortingOrder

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

### fun_random.gui.battle_results.packers.fun_packers.SortingOrder._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.SortingOrder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.StatsValueType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "FLOAT", 
    "INTEGER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.StatsValueType._member_type_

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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.StatsValueType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.battle_results.packers.fun_packers.TeamStats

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

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._PLAYER_INFO_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._PLAYER_MODEL_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._STATS_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._getAlternativeSortingParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._packEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, efficiencyModel, summarizeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._packShownColumns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, columnsModel, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._packSortingParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._packTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, teamModel, teamData, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.TeamStats.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.TeamStats.packPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, playerModel, summarizeInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.TeamStatsColumnTypes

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

### fun_random.gui.battle_results.packers.fun_packers.TeamStatsColumnTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStatsColumnTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.VEHICLE_CLASS_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.battle_results.packers.fun_packers.getEventID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.battle_results.packers.fun_packers.getLeftAdditionalBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.getTotalCreditsToShow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_packers.getTotalCrystalsToShow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.getTotalFreeXPToShow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.getTotalGoldToShow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.getTotalTMenXPToShow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.getTotalXPToShow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.isAdditionalXpBonusAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.isCreditsShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, hasFines, _, reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_packers.isCrystalShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, hasFines, _, __)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.isFreeXpShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, hasFines, rewardValues, reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.isFunAddXpBonusStatusAcceptable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (status, reusable, hasPremiumPlus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.isGoldShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, hasFines, rewardValues, reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.isTmenXpShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.packers.fun_packers.isXpShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, hasFines, _, reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- fun_random.gui.battle_results.packers.fun_packers.EfficiencyParamConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.EfficiencyParamConstants - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.EfficiencyParamConstants._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.PersonalRewards - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.PersonalRewards - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.PersonalRewards.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.PersonalRewards - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.PersonalRewards._ITEM_MODEL_CLS (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.PersonalRewards - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.PersonalRewards._getShownRewards (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.PersonalRewards - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.PersonalRewards._hasFines (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.PersonalRewards - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.PersonalRewards._getAllRewardValues (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunBattleType - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunBattleType - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunBattleType._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.setValue (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.setParamValueType (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.getValue (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.getParamValueType (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus - **INHERITS** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus._getXpAdditionalBonusStatus (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus._updateLeftCount (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.BattleInfo - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.BattleInfo - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.BattleInfo._getFinishReasonResource (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.BattleInfo - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.BattleInfo._getWinStatus (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.BattleInfo - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.BattleInfo.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.BattleInfo - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.BattleInfo._packTeamResult (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomBattleInfo - **INHERITS** -> gui.battle_results.presenters.packers.battle_info.BattleInfo (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomBattleInfo - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomBattleInfo - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomBattleInfo - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunRandomBattleInfo.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunEfficiencyParameterCount - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel.setParameters (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel.getParametersType (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel.getParameters (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalRewards - **INHERITS** -> gui.battle_results.presenters.packers.personal_rewards.PersonalRewards (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalRewards - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalRewards._ITEM_MODEL_CLS (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStatsColumnTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.TeamStatsColumnTypes - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.TeamStatsColumnTypes._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalEfficiency - **INHERITS** -> gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalEfficiency - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalEfficiency - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalEfficiency._getParameterList (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunRewardTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRewardTypes - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunRewardTypes._member_type_ (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency._createParameterModel (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency._getParameterList (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency._EFFICIENCY_ITEM_MODEL_CLS (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.TeamStats._packSortingParams (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.TeamStats._PLAYER_INFO_PACKER (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.TeamStats._getAlternativeSortingParams (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.TeamStats.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.TeamStats.packPlayer (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.TeamStats._packTeam (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.TeamStats._STATS_PACKER (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.TeamStats._PLAYER_MODEL_CLS (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.TeamStats._packEfficiency (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.TeamStats._packShownColumns (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.userNames (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getSquadIndex (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getUserStatusType (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.vehicle (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getDetailedStatisticsType (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setSquadIndex (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getDatabaseID (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setIsPersonal (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getDetailedStatistics (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getIsPersonal (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getPlayerIndex (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setDetailedStatistics (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setDatabaseID (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getUserNamesType (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.userStatus (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getEfficiencyValuesType (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setPlayerIndex (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getVehicleType (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.efficiencyValues (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier._updateLeftCount (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier.updateModel (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier._getXpAdditionalBonusStatus (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.SortingOrder - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.SortingOrder - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.SortingOrder._member_type_ (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.VEHICLE_CLASS_NAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.StatsValueType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.StatsValueType - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.StatsValueType._member_type_ (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.battle_results.packers.fun_packers - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats - **INHERITS** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats._PLAYER_MODEL_CLS (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats._packEfficiency (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomRewardItemModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_results.reward_item_model.RewardItemModel (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomRewardItemModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_packers.FunRandomRewardItemModel._initialize (Runtime class dictionary)