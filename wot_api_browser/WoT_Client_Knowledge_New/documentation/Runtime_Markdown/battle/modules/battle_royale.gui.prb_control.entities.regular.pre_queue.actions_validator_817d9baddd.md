# battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator
- **Objects:** 67
- **Updated:** 2026-12-02 10:57:47

## Objects

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "BattleRoyaleActionsValidator", 
    "BattleRoyaleValidator", 
    "IBattleRoyaleController", 
    "PRE_QUEUE_RESTRICTION", 
    "PreQueueActionsValidator", 
    "PrimeTimeStatus", 
    "ValidationResult", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_createStateValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Equipment and Consumables, Matchmaker and Matchmaking, Vehicles

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Vehicles

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.g_currentVehicle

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Vehicles

## Relationships

- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._make (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._replace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator._createStateValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)