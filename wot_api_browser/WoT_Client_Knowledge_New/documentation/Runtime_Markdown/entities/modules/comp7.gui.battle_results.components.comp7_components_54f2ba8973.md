# comp7.gui.battle_results.components.comp7_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/comp7.gui.battle_results.components.comp7_components
- **Objects:** 109
- **Updated:** 2026-12-02 10:58:03

## Objects

### comp7.gui.battle_results.components.comp7_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/battle_results/components/comp7_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BattleState", 
    "COMP7_CONSTS", 
    "COMP7_TOOLTIPS", 
    "Comp7RankBlock", 
    "EXTRA_RANK_TAG", 
    "FairplayViolations", 
    "IComp7Controller", 
    "IsDeserterFlag", 
    "PLAYER_TEAM_RESULT", 
    "PrestigePointsBlock", 
    "R", 
    "SeasonName", 
    "TournamentRatingPointsBlock", 
    "TrainingRatingPointsBlock", 
    "absolute_import", 
    "backport", 
    "base", 
    "checkIfDeserter", 
    "comp7_core_model_helpers", 
    "comp7_i18n_helpers", 
    "comp7_shared", 
    "dependency", 
    "getFormattedRating", 
    "isQualificationBattle", 
    "text_styles"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.BattleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DEFEAT", 
    "INPROGRESS", 
    "NOTPLAYED", 
    "VICTORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.BattleState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.BattleState"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.COMP7_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "COMP7_QUALIFICATION_SUB_TASK_UI", 
    "COMP7_RANK_SUB_TASK_UI", 
    "COMP7_SHOP_ID", 
    "ILLUMINATION_FLARE", 
    "RECON_FLIGHT", 
    "ROLE_SKILL_AGGRESSIVE_DETECTION", 
    "ROLE_SKILL_ALLY_SUPPORT", 
    "ROLE_SKILL_AOE_HEAL", 
    "ROLE_SKILL_AOE_INSPIRE", 
    "ROLE_SKILL_ARTYLLERY_SUPPORT", 
    "ROLE_SKILL_BERSERK", 
    "ROLE_SKILL_CONCENTRATION", 
    "ROLE_SKILL_FAST_RECHARGE", 
    "ROLE_SKILL_HUNTER", 
    "ROLE_SKILL_JUGGERNAUT", 
    "ROLE_SKILL_MARCH", 
    "ROLE_SKILL_POINT_RECON", 
    "ROLE_SKILL_RISKY_ATTACK", 
    "ROLE_SKILL_RISKY_ATTACK_HEAL", 
    "ROLE_SKILL_SLOT_ANIM_NEXT_LEVEL", 
    "ROLE_SKILL_SLOT_ANIM_NONE", 
    "ROLE_SKILL_SLOT_ANIM_PROGRESS", 
    "ROLE_SKILL_SNIPER", 
    "ROLE_SKILL_SURE_SHOT", 
    "STATUS_MARKER_CONFIRMED_STATE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.COMP7_TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_CALENDAR_DAY_INFO", 
    "COMP7_GIFT_TOKEN", 
    "COMP7_LOBBY_SET", 
    "COMP7_ROLE_SKILL_LOBBY_TOOLTIP", 
    "COMP7_SELECTABLE_REWARD", 
    "COMP7_SELECTOR_INFO", 
    "COMP7_SELECTOR_UNAVAILABLE_INFO", 
    "TOURNAMENT_COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "TRAINING_COMP7_BATTLE_RESULTS_RATING_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_Comp7RankBlock__comp7Controller", 
    "_Comp7RankBlock__getDescription", 
    "_Comp7RankBlock__getQualificationDescription", 
    "_Comp7RankBlock__getQualificationIcon", 
    "_Comp7RankBlock__getQualificationTitle", 
    "_Comp7RankBlock__getRatingDiff", 
    "_Comp7RankBlock__getTitle", 
    "_Comp7RankBlock__setProgressionData", 
    "_Comp7RankBlock__setQualificationData", 
    "descr", 
    "hasProgressBar", 
    "icon", 
    "linkage", 
    "progressBegin", 
    "progressCurrent", 
    "progressTotal", 
    "ratingDiff", 
    "ratingTotal", 
    "setRecord", 
    "title"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, achievedRating, division)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getQualificationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (teamResult, isDeserter, battleNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getQualificationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (teamResult, isDeserter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getQualificationTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getRatingDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (achievedRating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (division, prevDivision)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__setProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__setQualificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarResults, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.descr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.hasProgressBar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.linkage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.progressBegin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.progressCurrent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.progressTotal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.ratingDiff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.ratingTotal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.EXTRA_RANK_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

extra

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.FairplayViolations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AFK", 
    "AFK_NO_WARNING_MSG", 
    "BR_DESERTER", 
    "COMP7_DESERTER", 
    "COMP7_DESERTER_NO_WARNING_MSG", 
    "COMP7_LIGHT_DESERTER", 
    "DESERTER", 
    "EPIC_DESERTER", 
    "EVENT_AFK", 
    "EVENT_DESERTER", 
    "FUN_RANDOM_AFK", 
    "FUN_RANDOM_AFK_NO_WARNING_MSG", 
    "FUN_RANDOM_DESERTER", 
    "GRINCH_AFK", 
    "GRINCH_DESERTER", 
    "LS_AFK", 
    "LS_AFK_WARNING_MSG", 
    "LS_DESERTER", 
    "SUICIDE", 
    "_FairplayViolations__type2violations", 
    "_FairplayViolations__violation2type", 
    "getViolationType", 
    "getViolationsByType", 
    "setViolationType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.FairplayViolations.getViolationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.FairplayViolations"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.FairplayViolations.getViolationsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.FairplayViolations"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.FairplayViolations.setViolationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationName, violationType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.FairplayViolations"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Resources and Configuration

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Social Features and Communication

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Store and Purchases

### comp7.gui.battle_results.components.comp7_components.IsDeserterFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.IsDeserterFlag._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IsDeserterFlag"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.PLAYER_TEAM_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "isVisible", 
    "label", 
    "setRecord", 
    "tooltip", 
    "value"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.SeasonName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.SeasonName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.SeasonName"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.TournamentRatingPointsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Clans and Team Play, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.TournamentRatingPointsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.TournamentRatingPointsBlock"
}

**Additional Topics:** User Interface, Battle Logic, Clans and Team Play, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.TrainingRatingPointsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.TrainingRatingPointsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.TrainingRatingPointsBlock"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.checkIfDeserter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, fairplayViolation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.getFormattedRating

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rating)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.components.comp7_components.isQualificationBattle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avatarResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Equipment and Consumables

## Relationships

- comp7.gui.battle_results.components.comp7_components - **IMPORTS** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers (Runtime module namespace reference)
- comp7.gui.battle_results.components.comp7_components.PLAYER_TEAM_RESULT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getQualificationIcon (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.setRecord (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.title (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getQualificationTitle (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.progressCurrent (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.progressTotal (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getDescription (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.icon (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.linkage (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.progressBegin (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.ratingTotal (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.ratingDiff (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__setProgressionData (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getTitle (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.hasProgressBar (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.descr (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getRatingDiff (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__setQualificationData (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getQualificationDescription (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.value (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.isVisible (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.tooltip (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.setRecord (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.label (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.SeasonName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.SeasonName - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.SeasonName._member_type_ (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.gui.battle_results.components.comp7_components - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_results.components.comp7_components.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.TrainingRatingPointsBlock - **INHERITS** -> comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.TrainingRatingPointsBlock - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.TrainingRatingPointsBlock.setRecord (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.BattleState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.BattleState - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.BattleState._member_type_ (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers (Runtime module namespace reference)
- comp7.gui.battle_results.components.comp7_components - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.battle_results.components.comp7_components.IsDeserterFlag - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.IsDeserterFlag - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.IsDeserterFlag._convert (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.TournamentRatingPointsBlock - **INHERITS** -> comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.TournamentRatingPointsBlock - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.TournamentRatingPointsBlock.setRecord (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.battle_results.components.comp7_components.COMP7_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- comp7.gui.battle_results.components.comp7_components.FairplayViolations - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.FairplayViolations - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.FairplayViolations.getViolationsByType (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.FairplayViolations - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.FairplayViolations.setViolationType (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.FairplayViolations - **DECLARES_METHOD** -> comp7.gui.battle_results.components.comp7_components.FairplayViolations.getViolationType (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.COMP7_TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)