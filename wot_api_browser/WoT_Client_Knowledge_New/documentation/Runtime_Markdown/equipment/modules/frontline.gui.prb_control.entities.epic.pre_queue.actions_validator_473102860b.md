# frontline.gui.prb_control.entities.epic.pre_queue.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.prb_control.entities.epic.pre_queue.actions_validator
- **Objects:** 148
- **Updated:** 2026-12-02 10:59:16

## Objects

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/prb_control/entities/epic/pre_queue/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "EpicActionsValidator", 
    "EpicVehicleValidator", 
    "IEpicBattleMetaGameController", 
    "ILobbyContext", 
    "PREBATTLE_RESTRICTION", 
    "PRE_QUEUE_RESTRICTION", 
    "PreQueueActionsValidator", 
    "ValidationResult", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "isAnnouncedCycleState", 
    "isVehLevelUnlockableInBattle"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EpicActionsValidator__epicController", 
    "_createVehiclesValidator", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicVehicleValidator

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicVehicleValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicVehicleValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "CREW_NOT_FULL", 
    "HAS_PLAYER_IN_BATTLE", 
    "LIMIT_AMMO", 
    "LIMIT_AT_SPG", 
    "LIMIT_CLASSES", 
    "LIMIT_CLASS_LEVEL", 
    "LIMIT_COMPONENTS", 
    "LIMIT_HEAVY_TANK", 
    "LIMIT_LEVEL", 
    "LIMIT_LIGHT_TANK", 
    "LIMIT_MAX_COUNT", 
    "LIMIT_MAX_OBSERVERS", 
    "LIMIT_MEDIUM_TANK", 
    "LIMIT_MIN_COUNT", 
    "LIMIT_NATIONS", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_SHELLS", 
    "LIMIT_SPG", 
    "LIMIT_TAGS", 
    "LIMIT_TOTAL_LEVEL", 
    "LIMIT_VEHICLES", 
    "PREVIEW_VEHICLE_IS_PRESENT", 
    "SERVER_LIMITS", 
    "TEAM_IS_IN_QUEUE", 
    "TUTORIAL_NOT_FINISHED", 
    "UNDEFINED", 
    "UNIT_NOT_FULL", 
    "UNSUITABLE_VEHICLE_FOR_BATTLE_ROYALE", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CLASS_LIMITS", 
    "VEHICLE_EPIC_ONLY", 
    "VEHICLE_GROUP_IS_NOT_READY", 
    "VEHICLE_GROUP_MIN", 
    "VEHICLE_GROUP_REQUIRED", 
    "VEHICLE_IGR_RENTALS_IS_OVER", 
    "VEHICLE_INVALID_STATES", 
    "VEHICLE_IN_BATTLE", 
    "VEHICLE_IN_PREMIUM_IGR_ONLY", 
    "VEHICLE_NOT_PRESENT", 
    "VEHICLE_NOT_READY", 
    "VEHICLE_NOT_SUPPORTED", 
    "VEHICLE_RENTALS_IS_OVER", 
    "VEHICLE_ROAMING", 
    "VEHICLE_ROTATION_GROUP_LOCKED", 
    "VEHICLE_TELECOM_RENTALS_IS_OVER", 
    "VEHICLE_WILL_BE_UNLOCKED", 
    "VEHICLE_WOT_PLUS_EXCLUSIVE_UNAVAILABLE", 
    "getVehClassRestrictions", 
    "getVehClassTags", 
    "inVehClassLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, search)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BAN_IS_SET", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_NO_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MODE_IS_IN_PREANNOUNCE", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "MODE_SEASON_ENDED", 
    "QUALIFICATION_RESULTS_PROCESSING", 
    "UNDEFINED", 
    "VEHICLE_LIMITS", 
    "VEHICLE_WILL_BE_UNLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_createPreviewVehiclesValidator", 
    "_createStateValidator", 
    "_createTutorialValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.g_currentVehicle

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.isAnnouncedCycleState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (frontlineState=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.isVehLevelUnlockableInBattle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

## Relationships

- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator._createVehiclesValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicVehicleValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicVehicleValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicVehicleValidator._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult._make (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult._replace (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getCredentials (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getRegionCode (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getServerSettings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isAccountComplete (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getPeripheryName (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.setCredentials (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.update (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.setServerSettings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.setAccountComplete (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getBattlesCount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.clear (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getGuiCtx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.collectUiStats (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)