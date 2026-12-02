# battle_royale.gui.impl.lobby.views.battle_royale_hangar_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.views.battle_royale_hangar_view
- **Objects:** 307
- **Updated:** 2026-12-02 10:57:43

## Objects

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_royale_hangar_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "AccountStyles", 
    "AlertMessagePresenter", 
    "BattleRoyaleEventPresenter", 
    "BattleRoyaleHangarView", 
    "BattleRoyaleHangarWindow", 
    "BattleRoyaleUserMissionsPresenter", 
    "BattleRoyaleVehicleFiltersPresenter", 
    "BattleRoyaleVehiclesInventoryPresenter", 
    "BattleTypeSelectorPresenter", 
    "ClientSelectableCameraObject", 
    "EVENT_BUS_SCOPE", 
    "HangarSelectableLogic", 
    "HeaderPresenter", 
    "HeroTankPresenter", 
    "IBattleRoyaleController", 
    "IRoutableView", 
    "LoadoutContainerPresenter", 
    "LootboxEntryPointPresenter", 
    "MainMenuPresenter", 
    "R", 
    "REQ_CRITERIA", 
    "RouterModel", 
    "RoyaleCarouselFilter", 
    "SpaceInteractionPresenter", 
    "SubstateRouter", 
    "VIEW_ALIAS", 
    "VehiclesFilterComponent", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "_logger", 
    "absolute_import", 
    "app_getter", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "getLobbyStateMachine", 
    "getMenuItems", 
    "logging", 
    "nextTick", 
    "showLobbyMenu", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_AccountStyles__onCacheResync", 
    "_AccountStyles__updateCriteria", 
    "_customizationService", 
    "_itemsCache", 
    "criteria", 
    "destroy", 
    "initialize", 
    "recalculate", 
    "vehiclesWith3DStyles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles"
  ]
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles._AccountStyles__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Vehicle Customization, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles._AccountStyles__updateCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.recalculate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.vehiclesWith3DStyles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_AlertMessagePresenter__battleRoyaleController", 
    "_AlertMessagePresenter__lobbyContext", 
    "_AlertMessagePresenter__onChangeServer", 
    "_AlertMessagePresenter__update", 
    "_AlertMessagePresenter__updateBattleSchedule", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._AlertMessagePresenter__onChangeServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._AlertMessagePresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._AlertMessagePresenter__updateBattleSchedule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Timers and Scheduling

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BattleRoyaleEventPresenter__battleRoyaleController", 
    "_BattleRoyaleEventPresenter__lobbyContext", 
    "_BattleRoyaleEventPresenter__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter._BattleRoyaleEventPresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_BattleRoyaleHangarView__app", 
    "_BattleRoyaleHangarView__battleRoyalVehicleCriteria", 
    "_BattleRoyaleHangarView__createSelectableLogic", 
    "_BattleRoyaleHangarView__escapeHandler", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_initialize", 
    "_onLoading", 
    "_onShown", 
    "_subscribe", 
    "_unsubscribe", 
    "getRouterModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._BattleRoyaleHangarView__app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._BattleRoyaleHangarView__battleRoyalVehicleCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._BattleRoyaleHangarView__createSelectableLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._BattleRoyaleHangarView__escapeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleRoyaleHangarWindow__BACKGROUND_ALPHA", 
    "_BattleRoyaleHangarWindow__battleRoyale", 
    "_onReady"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarWindow._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarWindow"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BATTLE_ROYALE_WIDGET_ALIAS", 
    "_CHILDREN", 
    "_WIDGET_ALIAS", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addChild"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter._BATTLE_ROYALE_WIDGET_ALIAS

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter"
}

**Additional Topics:** XML and Game Configuration

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter._WIDGET_ALIAS

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter"
}

**Additional Topics:** XML and Game Configuration

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter._addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_BattleRoyaleVehicleFiltersPresenter__onCarouselSettingsChange", 
    "_BattleRoyaleVehicleFiltersPresenter__readSettings", 
    "_BattleRoyaleVehicleFiltersPresenter__settingsCore", 
    "_BattleRoyaleVehicleFiltersPresenter__updateCarousel", 
    "_BattleRoyaleVehicleFiltersPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__onCarouselSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter"
}

**Additional Topics:** Hangar and Garage, Battle Logic, Equipment and Consumables, Resources and Configuration

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__readSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__updateCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter"
}

**Additional Topics:** Hangar and Garage, Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_BattleRoyaleVehiclesInventoryPresenter__brController", 
    "_BattleRoyaleVehiclesInventoryPresenter__customizationService", 
    "_BattleRoyaleVehiclesInventoryPresenter__getVehicleStatus", 
    "_BattleRoyaleVehiclesInventoryPresenter__itemsCache", 
    "_BattleRoyaleVehiclesInventoryPresenter__onCacheResync", 
    "_BattleRoyaleVehiclesInventoryPresenter__onSelectVehicle", 
    "_BattleRoyaleVehiclesInventoryPresenter__onUpdateVehicles", 
    "_BattleRoyaleVehiclesInventoryPresenter__onVehicleChanged", 
    "_BattleRoyaleVehiclesInventoryPresenter__onVehicleClientStateChanged", 
    "_BattleRoyaleVehiclesInventoryPresenter__rentalsCtrl", 
    "_BattleRoyaleVehiclesInventoryPresenter__setItem", 
    "_BattleRoyaleVehiclesInventoryPresenter__setupCurrentVehicle", 
    "_BattleRoyaleVehiclesInventoryPresenter__setupVehicles", 
    "_BattleRoyaleVehiclesInventoryPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__getVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onUpdateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onVehicleClientStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setupCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setupVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._toModelItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_BattleTypeSelectorPresenter__addListeners", 
    "_BattleTypeSelectorPresenter__battleRoyaleController", 
    "_BattleTypeSelectorPresenter__onSelectTab", 
    "_BattleTypeSelectorPresenter__onSubModeUpdated", 
    "_BattleTypeSelectorPresenter__removeListeners", 
    "_BattleTypeSelectorPresenter__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__onSelectTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__onSubModeUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.deselectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onDeselect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onSelect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.switchCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_HangarSelectableLogic__fade3DEntity", 
    "_HangarSelectableLogic__hangarSpace", 
    "_HangarSelectableLogic__highlight3DEntity", 
    "_HangarSelectableLogic__onMouseEnter", 
    "_filterEntity", 
    "_onMouseDown", 
    "_onMouseEnter", 
    "_onMouseExit", 
    "_onMouseUp", 
    "_onNotifyCursorOver3dScene", 
    "fini", 
    "init"
  ], 
  "bases": [
    "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Controls and Input

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._filterEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Controls and Input

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Controls and Input

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onMouseExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Controls and Input

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Controls and Input

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onNotifyCursorOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isCursorOver3dScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_HeaderPresenter__battleRoyaleController", 
    "_HeaderPresenter__itemsCache", 
    "_HeaderPresenter__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter._HeaderPresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_HeroTankPresenter__clearMarkers", 
    "_HeroTankPresenter__fillHeroTank", 
    "_HeroTankPresenter__getCorrectedMarkerPosition", 
    "_HeroTankPresenter__itemsCache", 
    "_HeroTankPresenter__onCacheResync", 
    "_HeroTankPresenter__space", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._HeroTankPresenter__clearMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._HeroTankPresenter__fillHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._HeroTankPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IRoutableView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IRoutableView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IRoutableView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BATTLE_ROYALE_LOADOUT", 
    "_CHILDREN", 
    "_LoadoutContainerPresenter__onCurrentVehicleChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addChild", 
    "_getEvents", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._BATTLE_ROYALE_LOADOUT

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._LoadoutContainerPresenter__onCurrentVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_LootboxEntryPointPresenter__fillEventInfo", 
    "_LootboxEntryPointPresenter__getEnabled", 
    "_LootboxEntryPointPresenter__getEventExpireTime", 
    "_LootboxEntryPointPresenter__itemsCache", 
    "_LootboxEntryPointPresenter__lobbyContext", 
    "_LootboxEntryPointPresenter__lootBoxes", 
    "_LootboxEntryPointPresenter__onAvailabilityChanged", 
    "_LootboxEntryPointPresenter__onBoxesCountChanged", 
    "_LootboxEntryPointPresenter__onLootBoxesStatusChanged", 
    "_LootboxEntryPointPresenter__onServerSettingsChanged", 
    "_LootboxEntryPointPresenter__showMain", 
    "_LootboxEntryPointPresenter__updateBoxesCount", 
    "_LootboxEntryPointPresenter__updateTime", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__fillEventInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEventExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onAvailabilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onBoxesCountChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onLootBoxesStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__showMain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_MainMenuPresenter__clansMenuItemExists", 
    "_MainMenuPresenter__lobbyContext", 
    "_MainMenuPresenter__onServerSettingsChanged", 
    "_MainMenuPresenter__removeClanIconFromMemory", 
    "_MainMenuPresenter__requestClanEmblem", 
    "_MainMenuPresenter__techTreeEventsListener", 
    "_MainMenuPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_navigateTo", 
    "_onLoading", 
    "onClanEmblem32x32Received", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.shared.view_helpers.emblems.ClanEmblemsHelper", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__requestClanEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._navigateTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter.onClanEmblem32x32Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Battle Logic, Vehicle Customization, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getParams", 
    "getRoute", 
    "navigateBack", 
    "navigateTo", 
    "setParams", 
    "setRoute"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel.getRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel.setParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel.setRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getFromServerStorage", 
    "_setCriteriaGroups"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

**Additional Topics:** Hangar and Garage, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter._getFromServerStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultFilters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter"
}

**Additional Topics:** Hangar and Garage, Battle Logic, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter._setCriteriaGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter"
}

**Additional Topics:** Hangar and Garage, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fade3DEntityAndHideTT", 
    "_finalize", 
    "_getEvents", 
    "_highlight3DEntityAndShowTT", 
    "_onCursorOver3DScene", 
    "_onLoading", 
    "_onMoveSpace", 
    "onFade3DEntity", 
    "onHighlight3DEntity", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._fade3DEntityAndHideTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._highlight3DEntityAndShowTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._onCursorOver3DScene

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._onMoveSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter.onFade3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter.onHighlight3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehiclesFilterComponent__createVehiclesDict", 
    "_VehiclesFilterComponent__onCacheResync", 
    "_itemsCache", 
    "_setCriteria", 
    "criteria", 
    "destroy", 
    "initialize", 
    "vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent._setCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent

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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.app_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "appLoader"
  ], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.g_currentVehicle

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.getMenuItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Timers and Scheduling

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.showLobbyMenu

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

## Relationships

- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__onCarouselSettingsChange (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__updateModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__updateCarousel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__readSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__onSelectTab (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__addListeners (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__removeListeners (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__onSubModeUpdated (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent - **INHERITS** -> gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent._setCriteria (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent.vehicles (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent.criteria (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent.initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent.destroy (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.app_getter - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel.getParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel.setRoute (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel.getRoute (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel.setParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IRoutableView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IRoutableView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IRoutableView.getRouterModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter.onEnterState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter.isObservingState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl._onClosed (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl._onMinimize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.center (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.area (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.move (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.cascade (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.windowModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter - **INHERITS** -> gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter._setCriteriaGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter._getFromServerStorage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter._BattleRoyaleEventPresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._onMoveSpace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._highlight3DEntityAndShowTT (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter.onHighlight3DEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._fade3DEntityAndHideTT (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter.onFade3DEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._onCursorOver3DScene (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic - **INHERITS** -> hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onMouseEnter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onMouseDown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._filterEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onMouseUp (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onMouseExit (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter._addChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter._WIDGET_ALIAS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter._BATTLE_ROYALE_WIDGET_ALIAS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view - **IMPORTS** -> logging (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.state (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.setState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView - **INHERITS** -> gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView.getRouterModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._unsubscribe (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._BattleRoyaleHangarView__escapeHandler (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._BattleRoyaleHangarView__createSelectableLogic (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._BattleRoyaleHangarView__app (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._subscribe (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._onShown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._BattleRoyaleHangarView__battleRoyalVehicleCriteria (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._getListeners (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._HeroTankPresenter__onCacheResync (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._HeroTankPresenter__clearMarkers (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._HeroTankPresenter__fillHeroTank (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._LoadoutContainerPresenter__onCurrentVehicleChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._addChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._BATTLE_ROYALE_LOADOUT (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onServerSettingsChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__showMain (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__fillEventInfo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onAvailabilityChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEventExpireTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateBoxesCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onLootBoxesStatusChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onBoxesCountChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles - **INHERITS** -> gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles._AccountStyles__updateCriteria (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles._AccountStyles__onCacheResync (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.vehiclesWith3DStyles (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.criteria (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.destroy (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.recalculate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._AlertMessagePresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._AlertMessagePresenter__updateBattleSchedule (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._AlertMessagePresenter__onChangeServer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarWindow - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarWindow._onReady (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter._HeaderPresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view - **IMPORTS** -> typing (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.NONE (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.SHELL (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.SECRET (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.BADGE (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.ALL (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter - **INHERITS** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._getCallbacks (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__updateModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__requestClanEmblem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter.onClanEmblem32x32Received (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._navigateTo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setupCurrentVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__getVehicleStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setupVehicles (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onUpdateVehicles (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onVehicleClientStateChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onSelectVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onCacheResync (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onVehicleChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._toModelItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__updateModel (Runtime class dictionary)