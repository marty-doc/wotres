# battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter
- **Objects:** 95
- **Updated:** 2026-12-02 10:57:46

## Objects

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/event_shop_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BattleRoyaleEventShopPresenter", 
    "BattleRoyaleOverlapCtrlMixin", 
    "EventShopModel", 
    "IBattleRoyaleController", 
    "IItemsCache", 
    "R", 
    "ShopButtonTooltipView", 
    "TooltipPositionerMixin", 
    "UserMissionChildPresenter", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "getSteelHunterProductsUrl", 
    "showShop"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "GROUP", 
    "_BattleRoyaleEventShopPresenter__battleRoyaleController", 
    "_BattleRoyaleEventShopPresenter__itemsCache", 
    "_BattleRoyaleEventShopPresenter__onOpenShop", 
    "_BattleRoyaleEventShopPresenter__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._BattleRoyaleEventShopPresenter__onOpenShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._BattleRoyaleEventShopPresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter"
}

**Additional Topics:** Events and Handlers

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleOverlapCtrlMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_onVisibleRouteChanged"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleOverlapCtrlMixin"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getBalance", 
    "getIsWGMoneyAvailable", 
    "openShop", 
    "setBalance", 
    "setIsWGMoneyAvailable"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel.getIsWGMoneyAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel.setBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel.setIsWGMoneyAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.R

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

**Additional Topics:** XML and Game Configuration

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TooltipPositionerMixin__onWindowPositionChanged", 
    "createToolTip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "GROUP", 
    "_notifyVisibilityChanged", 
    "_widgetService", 
    "isVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter._notifyVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter"
}

**Additional Topics:** Events and Handlers

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.getSteelHunterProductsUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter - **INHERITS** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._getCallbacks (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._BattleRoyaleEventShopPresenter__onOpenShop (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._BattleRoyaleEventShopPresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleOverlapCtrlMixin - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleOverlapCtrlMixin - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.items (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter.isVisible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter._notifyVisibilityChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel.getBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel.setIsWGMoneyAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel.getIsWGMoneyAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel.setBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel._initialize (Runtime class dictionary)