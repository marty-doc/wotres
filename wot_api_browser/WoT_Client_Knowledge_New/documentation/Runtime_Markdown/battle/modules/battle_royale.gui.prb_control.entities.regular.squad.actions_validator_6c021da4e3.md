# battle_royale.gui.prb_control.entities.regular.squad.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.prb_control.entities.regular.squad.actions_validator
- **Objects:** 76
- **Updated:** 2026-12-02 10:57:47

## Objects

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/squad/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BattleRoyalSquadSlotsValidator", 
    "BattleRoyaleSquadActionsValidator", 
    "CommanderValidator", 
    "IBattleRoyaleController", 
    "IS_DEVELOPMENT", 
    "PrimeTimeStatus", 
    "SquadActionsValidator", 
    "SquadVehiclesValidator", 
    "UNIT_RESTRICTION", 
    "UnitSlotsValidator", 
    "ValidationResult", 
    "_BattleRoyaleValidator", 
    "_BattleRoyaleVehiclesValidator", 
    "_UnitSlotsValidator", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite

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

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyalSquadSlotsValidator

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

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyalSquadSlotsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyalSquadSlotsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.CommanderValidator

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.CommanderValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.CommanderValidator"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.PrimeTimeStatus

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

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator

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

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator._createLevelsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadVehiclesValidator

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadVehiclesValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.UNIT_RESTRICTION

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

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.UnitSlotsValidator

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

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.UnitSlotsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.UnitSlotsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult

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

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleValidator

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

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_isValidMode", 
    "_isVehicleSuitableForMode"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator._isValidMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator._isVehicleSuitableForMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator._UnitSlotsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator._UnitSlotsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator._UnitSlotsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

## Relationships

- battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleValidator._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator._createLevelsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator._UnitSlotsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator._UnitSlotsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator._UnitSlotsValidator._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.UNIT_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult._make (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult._replace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyalSquadSlotsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyalSquadSlotsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyalSquadSlotsValidator._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator._isVehicleSuitableForMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator._isValidMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.UnitSlotsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.UnitSlotsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.UnitSlotsValidator._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.CommanderValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.CommanderValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.CommanderValidator._isEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadVehiclesValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo (Runtime class dictionary)