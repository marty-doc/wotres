# comp7_light.gui.impl.lobby.page.lobby_header

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.page.lobby_header
- **Objects:** 103
- **Updated:** 2026-12-02 10:58:44

## Objects

### comp7_light.gui.impl.lobby.page.lobby_header

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/page/lobby_header.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "Comp7LightFightStartPresenter", 
    "Comp7LightLobbyHeader", 
    "Comp7LightPrebattlePresenter", 
    "CreditsProvider", 
    "CrystalProvider", 
    "FreeXpProvider", 
    "GoldProvider", 
    "HeaderStatePresenter", 
    "LobbyHeader", 
    "NavigationPresenter", 
    "PremShopPresenter", 
    "R", 
    "ReservesEntryPointPresenter", 
    "UserAccountPresenter", 
    "VehiclesInfoPresenter", 
    "WalletPresenter", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightFightStartPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7LightFightStartPresenter__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents"
  ], 
  "bases": [
    "gui.impl.lobby.page.fight_start.FightStartPresenter"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightFightStartPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightFightStartPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightLobbyHeader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.page.lobby_header.LobbyHeader"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightLobbyHeader._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightLobbyHeader"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightPrebattlePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_Comp7LightPrebattlePresenter__comp7LightController", 
    "_Comp7LightPrebattlePresenter__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_update"
  ], 
  "bases": [
    "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightPrebattlePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightPrebattlePresenter"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightPrebattlePresenter._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightPrebattlePresenter"
}

**Additional Topics:** Battle Logic, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.CreditsProvider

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

**Additional Topics:** User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.page.lobby_header.CreditsProvider._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.CreditsProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.page.lobby_header.CreditsProvider.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.CreditsProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.page.lobby_header.CreditsProvider.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.CreditsProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.page.lobby_header.CrystalProvider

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

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.CrystalProvider._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.CrystalProvider"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.CrystalProvider.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.CrystalProvider"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.CrystalProvider.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.CrystalProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.FreeXpProvider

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

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.FreeXpProvider._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.FreeXpProvider"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.FreeXpProvider.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.FreeXpProvider"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.FreeXpProvider.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.FreeXpProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.GoldProvider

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

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.GoldProvider._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.GoldProvider"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.GoldProvider.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.GoldProvider"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.GoldProvider.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.GoldProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter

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

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._HeaderStatePresenter__onStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._HeaderStatePresenter__processRouteChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter"
}

**Additional Topics:** User Interface, Platform and System Integration

### comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_getPopOverLayer", 
    "_onLoading", 
    "setOldStyleViewFlag", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader.setOldStyleViewFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** User Interface, Vehicle Customization

### comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter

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

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__onInfoAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, infoAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, navigationAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__processRouteChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter"
}

**Additional Topics:** User Interface, Platform and System Integration

### comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__routeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter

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

**Additional Topics:** User Interface, Store and Purchases

### comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter._PremShopPresenter__onOpenExternalPremiumShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter"
}

**Additional Topics:** Store and Purchases, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter._PremShopPresenter__onPremShopUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter"
}

**Additional Topics:** User Interface, Store and Purchases

### comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter"
}

**Additional Topics:** User Interface, Store and Purchases

### comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Store and Purchases

### comp7_light.gui.impl.lobby.page.lobby_header.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter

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

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__openBoosterNavigation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateClanReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter"
}

**Additional Topics:** Clans and Team Play, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter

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

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenAccountDashboard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** User Interface, Store and Purchases

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenWotPlus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** User Interface, Store and Purchases

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onUserInfoUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onWotPlusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (setter, badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setModelBenefits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getEnabledBonuses, getBenefits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setModelBenefitsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabledBonuses, benefitsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateAnonymizedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateBadgeInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateClanInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Clans and Team Play, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updatePremiumInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** User Interface, Store and Purchases

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateSteamEmailStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateUserInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateWotPlusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter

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

**Additional Topics:** User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter"
}

**Additional Topics:** User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter"
}

**Additional Topics:** User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter"
}

**Additional Topics:** User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter"
}

**Additional Topics:** User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter"
}

**Additional Topics:** User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._toModelItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter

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

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrenciesUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrencyAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrencyChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

## Relationships

- comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter - **INHERITS** -> gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._HeaderStatePresenter__onStateChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._HeaderStatePresenter__processRouteChange (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.HeaderStatePresenter.getRouterModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateClanReserves (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__openBoosterNavigation (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightPrebattlePresenter - **INHERITS** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightPrebattlePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightPrebattlePresenter._update (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightPrebattlePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightPrebattlePresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__routeChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__onInfoAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__onNavigate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__processRouteChange (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._getCallbacks (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateClanInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setBadge (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateUserInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._unsubscribe (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onPremiumChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._subscribe (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenAccountDashboard (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updatePremiumInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateAnonymizedState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateWotPlusInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateBadgeInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setModelBenefits (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenWotPlus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setModelBenefitsList (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onUserInfoUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateSteamEmailStatus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._onConfigModelUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenPremium (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightLobbyHeader - **INHERITS** -> gui.impl.lobby.page.lobby_header.LobbyHeader (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightLobbyHeader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightLobbyHeader._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader.setOldStyleViewFlag (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader._getPopOverLayer (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.page.lobby_header.LobbyHeader.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.lobby_header.GoldProvider - **INHERITS** -> gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_header.GoldProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.GoldProvider.doAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.GoldProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.GoldProvider.fillModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.GoldProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.GoldProvider._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrencyChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrencyAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrenciesUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter._PremShopPresenter__onPremShopUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.PremShopPresenter._PremShopPresenter__onOpenExternalPremiumShop (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.CrystalProvider - **INHERITS** -> gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_header.CrystalProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.CrystalProvider.doAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.CrystalProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.CrystalProvider._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.CrystalProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.CrystalProvider.fillModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.CreditsProvider - **INHERITS** -> gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_header.CreditsProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.CreditsProvider.doAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.CreditsProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.CreditsProvider._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.CreditsProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.CreditsProvider.fillModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightFightStartPresenter - **INHERITS** -> gui.impl.lobby.page.fight_start.FightStartPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightFightStartPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.Comp7LightFightStartPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.FreeXpProvider - **INHERITS** -> gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_header.FreeXpProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.FreeXpProvider.doAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.FreeXpProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.FreeXpProvider._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_header.FreeXpProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.lobby_header.FreeXpProvider.fillModel (Runtime class dictionary)