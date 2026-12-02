# frontline.gui.prb_control.entities.epic.squad.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.prb_control.entities.epic.squad.actions_validator
- **Objects:** 119
- **Updated:** 2026-12-02 10:59:17

## Objects

### frontline.gui.prb_control.entities.epic.squad.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/prb_control/entities/epic/squad/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_EPIC", 
    "BalancedSquadVehiclesValidator", 
    "CommanderValidator", 
    "EpicSquadActionsValidator", 
    "EpicSquadSlotsValidator", 
    "IEpicBattleMetaGameController", 
    "SquadActionsValidator", 
    "SquadRestrictionsVehiclesValidator", 
    "SquadVehiclesValidator", 
    "UNIT_RESTRICTION", 
    "UnitStateValidator", 
    "ValidationResult", 
    "_EpicBalancedSquadVehiclesValidator", 
    "_EpicStateValidator", 
    "_EpicVehiclesValidator", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "time_utils"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_validate", 
    "addValidator", 
    "addWarning", 
    "removeValidator", 
    "removeWarning"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Security and Validation

### frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### frontline.gui.prb_control.entities.epic.squad.actions_validator.BalancedSquadVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.actions_validator.BalancedSquadVehiclesValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.BalancedSquadVehiclesValidator"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### frontline.gui.prb_control.entities.epic.squad.actions_validator.CommanderValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_isEnabled"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.CommanderValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.CommanderValidator"
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createSlotsValidator", 
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadActionsValidator"
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadActionsValidator"
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadActionsValidator"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadSlotsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadSlotsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadSlotsValidator"
}

**Additional Topics:** User Interface, Security and Validation

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadActionsValidator._createLevelsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadRestrictionsVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadRestrictionsVehiclesValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadRestrictionsVehiclesValidator"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getVehiclesInfo"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadVehiclesValidator"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.actions_validator.UNIT_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.UnitStateValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator.UnitStateValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.UnitStateValidator"
}

**Additional Topics:** User Interface, Security and Validation

### frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ValidationResult(isValid, restriction, ctx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Security and Validation

### frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### frontline.gui.prb_control.entities.epic.squad.actions_validator._EpicBalancedSquadVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_EpicBalancedSquadVehiclesValidator__epicCtrl", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.random.squad.actions_validator.BalancedSquadVehiclesValidator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.actions_validator._EpicBalancedSquadVehiclesValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator._EpicBalancedSquadVehiclesValidator"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### frontline.gui.prb_control.entities.epic.squad.actions_validator._EpicStateValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_EpicStateValidator__epicCtrl", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.entities.epic.squad.actions_validator._EpicStateValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.actions_validator._EpicStateValidator"
}

**Additional Topics:** User Interface, Security and Validation

### frontline.gui.prb_control.entities.epic.squad.actions_validator._EpicVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.actions_validator.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- frontline.gui.prb_control.entities.epic.squad.actions_validator._EpicVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadActionsValidator._createLevelsValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadRestrictionsVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadRestrictionsVehiclesValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadRestrictionsVehiclesValidator._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadSlotsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadSlotsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadSlotsValidator._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.CommanderValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.CommanderValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.CommanderValidator._isEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadActionsValidator._createStateValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.EpicSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic.squad.actions_validator._EpicBalancedSquadVehiclesValidator - **INHERITS** -> gui.prb_control.entities.random.squad.actions_validator.BalancedSquadVehiclesValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.actions_validator._EpicBalancedSquadVehiclesValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator._EpicBalancedSquadVehiclesValidator._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.BalancedSquadVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.BalancedSquadVehiclesValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.BalancedSquadVehiclesValidator._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.UNIT_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult._make (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult._replace (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator._EpicStateValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.actions_validator._EpicStateValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator._EpicStateValidator._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.UnitStateValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.UnitStateValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.UnitStateValidator._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadVehiclesValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo (Runtime class dictionary)