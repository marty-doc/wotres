# gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view
- **Objects:** 103
- **Updated:** 2026-12-02 11:12:58

## Objects

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/personal_reserves/tooltips/personal_reserves_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BoosterCategory", 
    "IBoostersController", 
    "IGoodiesCache", 
    "IWebController", 
    "PersonalReservesTooltipView", 
    "R", 
    "ReservesEntryPointModel", 
    "ViewImpl", 
    "ViewSettings", 
    "addDisabledCategories", 
    "addToReserveArrayByCategory", 
    "dependency", 
    "getActiveBoosters", 
    "getTotalLimitedReserves", 
    "getTotalReadyReserves", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.BoosterCategory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CLAN", 
    "EVENT", 
    "PERSONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.BoosterCategory._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.BoosterCategory"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getExpirableBoosters", 
    "isGameModeSupported", 
    "onBoostersDataUpdate", 
    "onClanReserveTick", 
    "onGameModeStatusChange", 
    "onPersonalReserveTick", 
    "selectRandomBattle", 
    "setCardHintSeenFor", 
    "shouldShowOnBoardingCardHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.getExpirableBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.isGameModeSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Entities and Components

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.setCardHintSeenFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.shouldShowOnBoardingCardHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Security and Validation

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView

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
    "_boosters", 
    "_canAddEmptySection", 
    "_getEvents", 
    "_goodiesCache", 
    "_isInClan", 
    "_onLoading", 
    "_update", 
    "_webCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._canAddEmptySection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._isInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.R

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

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getDisabledCategories", 
    "getDisabledCategoriesType", 
    "getExpiringReserveWillExpireSoon", 
    "getIsClanMember", 
    "getReserves", 
    "getReservesType", 
    "getTotalLimitedReserves", 
    "getTotalReserves", 
    "openBoosterNavigation", 
    "setDisabledCategories", 
    "setExpiringReserveWillExpireSoon", 
    "setIsClanMember", 
    "setReserves", 
    "setTotalLimitedReserves", 
    "setTotalReserves"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getDisabledCategories

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getDisabledCategoriesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getExpiringReserveWillExpireSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getIsClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

**Additional Topics:** Clans and Team Play, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getReservesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getTotalLimitedReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getTotalReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setDisabledCategories

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setExpiringReserveWillExpireSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setIsClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

**Additional Topics:** Clans and Team Play, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setTotalLimitedReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setTotalReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.addDisabledCategories

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modelArray, controller)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.addToReserveArrayByCategory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.getActiveBoosters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.getTotalLimitedReserves

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.getTotalReadyReserves

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.BoosterCategory - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.BoosterCategory - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.BoosterCategory._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.invalidate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.addListener (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getAccountProfile (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.requestUsers (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getClanCommonData (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.stop (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getClanDbID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.isLoggedOn (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.fini (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.sendRequest (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.login (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.removeListener (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getLimits (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getClanDossier (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.resyncLogin (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getWebRequester (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.isStarted (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.start (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.init (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.changeState (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getStateID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.onStateUpdated (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._update (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._canAddEmptySection (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._getEvents (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._isInClan (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getTotalReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setIsClanMember (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setDisabledCategories (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getIsClanMember (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setTotalLimitedReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setExpiringReserveWillExpireSoon (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getTotalLimitedReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setTotalReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getReservesType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getDisabledCategories (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getExpiringReserveWillExpireSoon (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getDisabledCategoriesType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.isGameModeSupported (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.getExpirableBoosters (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.shouldShowOnBoardingCardHint (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.setCardHintSeenFor (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.selectRandomBattle (Runtime class dictionary)