# holiday_ops.gui.impl.lobby.page.lobby_header

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.page.lobby_header
- **Objects:** 304
- **Updated:** 2026-12-02 11:19:25

## Objects

### holiday_ops.gui.impl.lobby.page.lobby_header

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/page/lobby_header.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BaseStateObserver", 
    "CreditsProvider", 
    "CrystalProvider", 
    "CurrentVehicleFilterComponent", 
    "Event", 
    "FightStartPresenter", 
    "FreeXpProvider", 
    "GoldProvider", 
    "HOBalancePresenter", 
    "HOEconomicBonusPresenter", 
    "HeaderStatePresenter", 
    "HolidayOpsState", 
    "IGlobalListener", 
    "IHolidayOpsController", 
    "LobbyHeader", 
    "LobbyHeaderModel", 
    "NavigationPresenter", 
    "PrebattlePresenter", 
    "PremShopPresenter", 
    "QUEUE_TYPE", 
    "R", 
    "ReservesEntryPointPresenter", 
    "UserAccountPresenter", 
    "VehiclesInfoPresenter", 
    "ViewComponent", 
    "WalletPresenter", 
    "WindowLayer", 
    "_HolidayOpsObserver", 
    "absolute_import", 
    "dependency", 
    "getLobbyStateMachine", 
    "isHOLobbyHeaderEnabled", 
    "typing", 
    "visitor"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.CreditsProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_exchangeRates", 
    "_getEvents", 
    "doAction", 
    "fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### holiday_ops.gui.impl.lobby.page.lobby_header.CreditsProvider._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.CreditsProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### holiday_ops.gui.impl.lobby.page.lobby_header.CreditsProvider.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.CreditsProvider"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### holiday_ops.gui.impl.lobby.page.lobby_header.CreditsProvider.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.CreditsProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### holiday_ops.gui.impl.lobby.page.lobby_header.CrystalProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getEvents", 
    "doAction", 
    "fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.CrystalProvider._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.CrystalProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.CrystalProvider.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.CrystalProvider"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.CrystalProvider.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.CrystalProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CurrentVehicleFilterComponent__createVehiclesDict", 
    "_CurrentVehicleFilterComponent__onVehicleChanged", 
    "_itemsCache", 
    "criteria", 
    "destroy", 
    "initialize", 
    "vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent._CurrentVehicleFilterComponent__createVehiclesDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent._CurrentVehicleFilterComponent__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_FightStartPresenter__createTooltipText", 
    "_FightStartPresenter__hangarGuiCtrl", 
    "_FightStartPresenter__lobbyContext", 
    "_FightStartPresenter__onUpdatePrbControls", 
    "_FightStartPresenter__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onFightButtonUpdate", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter._FightStartPresenter__createTooltipText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter._FightStartPresenter__onUpdatePrbControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter._onFightButtonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.FreeXpProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_exchangeRates", 
    "_getEvents", 
    "doAction", 
    "fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.FreeXpProvider._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.FreeXpProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.FreeXpProvider.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.FreeXpProvider"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.FreeXpProvider.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.FreeXpProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.GoldProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getEvents", 
    "_lobbyContext", 
    "doAction", 
    "fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.GoldProvider._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.GoldProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.GoldProvider.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.GoldProvider"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.GoldProvider.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.GoldProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_HOBalancePresenter__friendsService", 
    "_HOBalancePresenter__getCollectState", 
    "_HOBalancePresenter__isResourcesTabOpened", 
    "_HOBalancePresenter__onBalanceUpdated", 
    "_HOBalancePresenter__onCollectResources", 
    "_HOBalancePresenter__onCollectingUpdateLock", 
    "_HOBalancePresenter__onCollectingUpdateResource", 
    "_HOBalancePresenter__onDataUpdated", 
    "_HOBalancePresenter__onGoToResources", 
    "_HOBalancePresenter__onResourceCollected", 
    "_HOBalancePresenter__onServerSettingsChanged", 
    "_HOBalancePresenter__onSidebarSelected", 
    "_HOBalancePresenter__onTriggerHintsStateChanged", 
    "_HOBalancePresenter__onWalletChanged", 
    "_HOBalancePresenter__settingsCore", 
    "_HOBalancePresenter__stopNotification", 
    "_HOBalancePresenter__switchSubView", 
    "_HOBalancePresenter__triggerHintsController", 
    "_HOBalancePresenter__updateCollecting", 
    "_HOBalancePresenter__updatePanel", 
    "_HOBalancePresenter__updateResource", 
    "_HOBalancePresenter__updateResources", 
    "_HOBalancePresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_friendsService", 
    "_getEvents", 
    "_getListeners", 
    "_hoController", 
    "_initialize", 
    "_onLoading", 
    "createPopOverContent", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__getCollectState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__isResourcesTabOpened

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onBalanceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onCollectResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onCollectingUpdateLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onCollectingUpdateResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onGoToResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onResourceCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onSidebarSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onTriggerHintsStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onWalletChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__switchSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__updateCollecting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__updatePanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__updateResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__updateResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_HOEconomicBonusPresenter__celebrityController", 
    "_HOEconomicBonusPresenter__guiLoader", 
    "_HOEconomicBonusPresenter__hoController", 
    "_HOEconomicBonusPresenter__itemsCache", 
    "_HOEconomicBonusPresenter__onCelebCompletedTokensUpdated", 
    "_HOEconomicBonusPresenter__onCurrentVehicleChanged", 
    "_HOEconomicBonusPresenter__onDataUpdated", 
    "_HOEconomicBonusPresenter__onGoToAssignments", 
    "_HOEconomicBonusPresenter__updateBonusError", 
    "_HOEconomicBonusPresenter__updateEconomicBonusValues", 
    "_HOEconomicBonusPresenter__updateSelectedBonus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createPopOverContent", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._HOEconomicBonusPresenter__onCelebCompletedTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._HOEconomicBonusPresenter__onCurrentVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._HOEconomicBonusPresenter__onDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keys, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._HOEconomicBonusPresenter__onGoToAssignments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._HOEconomicBonusPresenter__updateBonusError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._HOEconomicBonusPresenter__updateEconomicBonusValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._HOEconomicBonusPresenter__updateSelectedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_HeaderStatePresenter__onStateChanged", 
    "_HeaderStatePresenter__processRouteChange", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "getRouterModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._HeaderStatePresenter__onStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._HeaderStatePresenter__processRouteChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_HolidayOpsState__DEFAULT_CAMERAS", 
    "_HolidayOpsState__friendsService", 
    "_HolidayOpsState__handleSelectedEntityUpdated", 
    "_HolidayOpsState__hangarSpace", 
    "_HolidayOpsState__hoController", 
    "_HolidayOpsState__restoreObjectCamera", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getView", 
    "_onEntered", 
    "_onExited", 
    "_switchCameraToTank", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin", 
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState._HolidayOpsState__restoreObjectCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Store and Purchases

### holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState._switchCameraToTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_LobbyHeader__hoController", 
    "_LobbyHeader__onHONavigationChanged", 
    "_LobbyHeader__onHOStateChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_getEvents", 
    "_getPopOverLayer", 
    "_onLoaded", 
    "_onLoading", 
    "isBalancePanelEnabled", 
    "isBonusPanelEnabled", 
    "isEventEnabled", 
    "onPrbEntitySwitched", 
    "setOldStyleViewFlag", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader._LobbyHeader__onHONavigationChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStateEntered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader._LobbyHeader__onHOStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader.isBalancePanelEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader.isBonusPanelEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader.isEventEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader.setOldStyleViewFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsHOEventEnabled", 
    "getIsHOPanelVisible", 
    "setIsHOEventEnabled", 
    "setIsHOPanelVisible"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.page.header.default_model.DefaultModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel.getIsHOEventEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel.getIsHOPanelVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel.setIsHOEventEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel.setIsHOPanelVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_NavigationPresenter__DESC_TO_BUTTON_TYPE", 
    "_NavigationPresenter__onInfoAction", 
    "_NavigationPresenter__onNavigate", 
    "_NavigationPresenter__processRouteChange", 
    "_NavigationPresenter__routeChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__onInfoAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, infoAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, navigationAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__processRouteChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__routeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_PrebattlePresenter__connectionMgr", 
    "_PrebattlePresenter__getBattleStatus", 
    "_PrebattlePresenter__lobbyContext", 
    "_PrebattlePresenter__onControlsDisable", 
    "_PrebattlePresenter__onControlsEnable", 
    "_PrebattlePresenter__onSetPrebattleCoolDown", 
    "_PrebattlePresenter__onUpdatePrbControls", 
    "_PrebattlePresenter__platoonCtrl", 
    "_PrebattlePresenter__processMMActiveTestConfirm", 
    "_PrebattlePresenter__setBattleButtonAlwaysOn", 
    "_PrebattlePresenter__setStates", 
    "_PrebattlePresenter__setVehicleInfo", 
    "_PrebattlePresenter__startBattleHandler", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onAction", 
    "_onArenaCreated", 
    "_onLoading", 
    "_onPlatoonMembersUpdate", 
    "_onPrebattleUpdate", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__getBattleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__onControlsDisable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__onControlsEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__onSetPrebattleCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__onUpdatePrbControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__processMMActiveTestConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__setBattleButtonAlwaysOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__setStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__startBattleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._onArenaCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._onPlatoonMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._onPrebattleUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_PremShopPresenter__loginManager", 
    "_PremShopPresenter__onOpenExternalPremiumShop", 
    "_PremShopPresenter__onPremShopUpdate", 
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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter._PremShopPresenter__onOpenExternalPremiumShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter._PremShopPresenter__onPremShopUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### holiday_ops.gui.impl.lobby.page.lobby_header.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### holiday_ops.gui.impl.lobby.page.lobby_header.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ReservesEntryPointPresenter__boosters", 
    "_ReservesEntryPointPresenter__goodiesCache", 
    "_ReservesEntryPointPresenter__openBoosterNavigation", 
    "_ReservesEntryPointPresenter__updateClanReserves", 
    "_ReservesEntryPointPresenter__updateModel", 
    "_ReservesEntryPointPresenter__webCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__openBoosterNavigation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateClanReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_UserAccountPresenter__anonymizerController", 
    "_UserAccountPresenter__badgesController", 
    "_UserAccountPresenter__gameSession", 
    "_UserAccountPresenter__itemsCache", 
    "_UserAccountPresenter__lobbyContext", 
    "_UserAccountPresenter__onOpenAccountDashboard", 
    "_UserAccountPresenter__onOpenPremium", 
    "_UserAccountPresenter__onOpenWotPlus", 
    "_UserAccountPresenter__onPremiumChanged", 
    "_UserAccountPresenter__onUserInfoUpdate", 
    "_UserAccountPresenter__onWotPlusStatusChanged", 
    "_UserAccountPresenter__setBadge", 
    "_UserAccountPresenter__setModelBenefits", 
    "_UserAccountPresenter__setModelBenefitsList", 
    "_UserAccountPresenter__steamRegistrationCtrl", 
    "_UserAccountPresenter__updateAnonymizedState", 
    "_UserAccountPresenter__updateBadgeInfo", 
    "_UserAccountPresenter__updateClanInfo", 
    "_UserAccountPresenter__updatePremiumInfo", 
    "_UserAccountPresenter__updateSteamEmailStatus", 
    "_UserAccountPresenter__updateUserInfo", 
    "_UserAccountPresenter__updateWotPlusInfo", 
    "_UserAccountPresenter__wgnpSteamAccCtrl", 
    "_UserAccountPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_onConfigModelUpdated", 
    "_onLoading", 
    "_subscribe", 
    "_unsubscribe", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenAccountDashboard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenWotPlus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onUserInfoUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onWotPlusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (setter, badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setModelBenefits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getEnabledBonuses, getBenefits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setModelBenefitsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabledBonuses, benefitsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateAnonymizedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateBadgeInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateClanInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updatePremiumInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateSteamEmailStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateUserInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateWotPlusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehiclesInfoPresenter__customizationService", 
    "_VehiclesInfoPresenter__fillVehicles", 
    "_VehiclesInfoPresenter__onUpdateVehicles", 
    "_VehiclesInfoPresenter__rentalsCtrl", 
    "_VehiclesInfoPresenter__setItem", 
    "_VehiclesInfoPresenter__setupVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._toModelItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent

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

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent"
}

### holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_WalletPresenter__onCurrenciesUpdate", 
    "_WalletPresenter__onCurrencyAction", 
    "_WalletPresenter__onCurrencyChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrenciesUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrencyAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrencyChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header._HolidayOpsObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onStateChanged"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header._HolidayOpsObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header._HolidayOpsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header._HolidayOpsObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header._HolidayOpsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header._HolidayOpsObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.page.lobby_header._HolidayOpsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.page.lobby_header.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.page.lobby_header.isHOLobbyHeaderEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent - **INHERITS** -> gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent._CurrentVehicleFilterComponent__createVehiclesDict (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent.vehicles (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent._CurrentVehicleFilterComponent__onVehicleChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent.criteria (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent.initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent.destroy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter - **INHERITS** -> gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._HeaderStatePresenter__onStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._HeaderStatePresenter__processRouteChange (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HeaderStatePresenter.getRouterModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver.onStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.BaseStateObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter._getListeners (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter._onFightButtonUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter._FightStartPresenter__createTooltipText (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.FightStartPresenter._FightStartPresenter__onUpdatePrbControls (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.FreeXpProvider - **INHERITS** -> gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.FreeXpProvider - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.FreeXpProvider.doAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.FreeXpProvider - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.FreeXpProvider._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.FreeXpProvider - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.FreeXpProvider.fillModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._getListeners (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__getCollectState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onCollectingUpdateLock (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onSidebarSelected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__stopNotification (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onCollectingUpdateResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__switchSubView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onCollectResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onResourceCollected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__isResourcesTabOpened (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__updatePanel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onBalanceUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__updateCollecting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onGoToResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onWalletChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__onTriggerHintsStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__updateResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOBalancePresenter._HOBalancePresenter__updateResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrencyChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrencyAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrenciesUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._HOEconomicBonusPresenter__onCurrentVehicleChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._HOEconomicBonusPresenter__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._HOEconomicBonusPresenter__updateEconomicBonusValues (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._HOEconomicBonusPresenter__updateSelectedBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._HOEconomicBonusPresenter__onGoToAssignments (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._HOEconomicBonusPresenter__onCelebCompletedTokensUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HOEconomicBonusPresenter._HOEconomicBonusPresenter__updateBonusError (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._getListeners (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__startBattleHandler (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._onPlatoonMembersUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._onAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._onPrebattleUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter.onArenaJoinFailure (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__setVehicleInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter.onKickedFromArena (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__onControlsDisable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter.onKickedFromQueue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__onSetPrebattleCoolDown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._onArenaCreated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__processMMActiveTestConfirm (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__onUpdatePrbControls (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__setBattleButtonAlwaysOn (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter.onEnqueueError (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__onControlsEnable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter.onPrbEntitySwitched (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__setStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter.onEnqueued (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__getBattleStatus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PrebattlePresenter.onDequeued (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState._getView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState._HolidayOpsState__restoreObjectCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState._onExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState._switchCameraToTank (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.HolidayOpsState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._getCallbacks (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateClanInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setBadge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateUserInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._unsubscribe (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onPremiumChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._subscribe (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenAccountDashboard (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updatePremiumInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateAnonymizedState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateWotPlusInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateBadgeInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setModelBenefits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenWotPlus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setModelBenefitsList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onUserInfoUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateSteamEmailStatus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._onConfigModelUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenPremium (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter._PremShopPresenter__onPremShopUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.PremShopPresenter._PremShopPresenter__onOpenExternalPremiumShop (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.GoldProvider - **INHERITS** -> gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.GoldProvider - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.GoldProvider.doAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.GoldProvider - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.GoldProvider.fillModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.GoldProvider - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.GoldProvider._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header._HolidayOpsObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header._HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header._HolidayOpsObserver.onStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header._HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header._HolidayOpsObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header._HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header._HolidayOpsObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateClanReserves (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__openBoosterNavigation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener.startGlobalListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header - **IMPORTS** -> frameworks_common.state_machine.visitor (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.page.header.default_model.DefaultModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel.getIsHOEventEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel.setIsHOPanelVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel.setIsHOEventEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeaderModel.getIsHOPanelVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__routeChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__onInfoAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__onNavigate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__processRouteChange (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.CrystalProvider - **INHERITS** -> gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.CrystalProvider - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.CrystalProvider.doAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.CrystalProvider - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.CrystalProvider._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.CrystalProvider - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.CrystalProvider.fillModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader.setOldStyleViewFlag (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader.isEventEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader.isBalancePanelEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader._LobbyHeader__onHOStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader.isBonusPanelEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader._LobbyHeader__onHONavigationChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader._getPopOverLayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader.onPrbEntitySwitched (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.LobbyHeader._onLoaded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.CreditsProvider - **INHERITS** -> gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.CreditsProvider - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.CreditsProvider.doAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.CreditsProvider - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.CreditsProvider._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.CreditsProvider - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.CreditsProvider.fillModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.page.lobby_header.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.page.lobby_header.Event - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.page.lobby_header.Event.clear (Runtime class dictionary)