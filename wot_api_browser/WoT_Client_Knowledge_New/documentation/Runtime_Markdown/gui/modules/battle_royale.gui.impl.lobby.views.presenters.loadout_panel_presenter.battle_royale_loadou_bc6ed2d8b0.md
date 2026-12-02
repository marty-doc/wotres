# battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter
- **Objects:** 114
- **Updated:** 2026-12-02 10:57:44

## Objects

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/battle_royale_loadout_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BattleRoyaleEquipmentModel", 
    "BattleRoyaleLoadoutPresenter", 
    "BattleRoyaleShellModel", 
    "EQUIPMENT_TYPES", 
    "IBattleRoyaleController", 
    "LoadoutViewModel", 
    "RespawnAbility", 
    "TOOLTIPS_CONSTANTS", 
    "ViewComponent", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "createTooltipData", 
    "dependency", 
    "showHangarVehicleConfigurator", 
    "time_utils"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getCooldownSeconds", 
    "getDescription", 
    "getIconName", 
    "getIntCD", 
    "getQuantity", 
    "getTitle", 
    "setCooldownSeconds", 
    "setDescription", 
    "setIconName", 
    "setIntCD", 
    "setQuantity", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.getCooldownSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.getIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.getQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.setCooldownSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.setIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.setIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.setQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_BattleRoyaleLoadoutPresenter__battleRoyaleController", 
    "_BattleRoyaleLoadoutPresenter__setEquipmentAndAbilities", 
    "_BattleRoyaleLoadoutPresenter__setRespawnAbility", 
    "_BattleRoyaleLoadoutPresenter__setShells", 
    "_BattleRoyaleLoadoutPresenter__showUpgrades", 
    "_BattleRoyaleLoadoutPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "getTooltipData", 
    "update"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__setEquipmentAndAbilities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__setRespawnAbility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (respawn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__setShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__showUpgrades

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIconName", 
    "getIntCD", 
    "getQuantity", 
    "setIconName", 
    "setIntCD", 
    "setQuantity"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel.getIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel.getQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel.setIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel.setIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel.setQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.EQUIPMENT_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController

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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getEquipment", 
    "getEquipmentType", 
    "getRespawnAbilityType", 
    "getShells", 
    "getShellsType", 
    "respawnAbility", 
    "setEquipment", 
    "setShells", 
    "showUpgrades"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel.getEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel.getEquipmentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel.getRespawnAbilityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel.getShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel.getShellsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel.respawnAbility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel.setEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel.setShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_RespawnAbility__brController", 
    "_getParams", 
    "getPlatoonRespawnPeriod", 
    "getPlatoonTimeToResurrect", 
    "getSoloRespawnPeriod"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility._getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility.getPlatoonRespawnPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility.getPlatoonTimeToResurrect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility.getSoloRespawnPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.TOOLTIPS_CONSTANTS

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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.showHangarVehicleConfigurator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

## Relationships

- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__updateModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__setEquipmentAndAbilities (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter.getTooltipData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__setShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__setRespawnAbility (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__showUpgrades (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter - **EXPOSES_RUNTIME_INSTANCE** -> items.EQUIPMENT_TYPES (Instance found in module global namespace)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel.getQuantity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel.setIconName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel.getIconName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel.getIntCD (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel.setQuantity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleShellModel.setIntCD (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel.getShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel.getRespawnAbilityType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel.setShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel.getEquipmentType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel.respawnAbility (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel.getShellsType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel.setEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.LoadoutViewModel.getEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.setDescription (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.setIconName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.setIntCD (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.getDescription (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.getIconName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.getTitle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.setQuantity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.getIntCD (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.getQuantity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.setCooldownSeconds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.getCooldownSeconds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.BattleRoyaleEquipmentModel.setTitle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility.getPlatoonTimeToResurrect (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility.getSoloRespawnPeriod (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility._getParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.RespawnAbility.getPlatoonRespawnPeriod (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.battle_royale_loadout_presenter.IBattleRoyaleController.getStats (Runtime class dictionary)