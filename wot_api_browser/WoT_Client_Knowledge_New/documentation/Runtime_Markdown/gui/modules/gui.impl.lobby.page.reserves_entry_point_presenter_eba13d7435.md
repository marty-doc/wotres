# gui.impl.lobby.page.reserves_entry_point_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.page.reserves_entry_point_presenter
- **Objects:** 152
- **Updated:** 2026-12-02 11:12:49

## Objects

### gui.impl.lobby.page.reserves_entry_point_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/page/reserves_entry_point_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BoosterCategory", 
    "BoosterModel", 
    "IBoostersController", 
    "IGoodiesCache", 
    "IWebController", 
    "PersonalReservesTooltipView", 
    "R", 
    "ReservesEntryPointModel", 
    "ReservesEntryPointPresenter", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "addDisabledCategories", 
    "addToReserveArrayByCategory", 
    "dependency", 
    "getActiveBoosters", 
    "getNearestExpiryTimeForToday", 
    "getTotalLimitedReserves", 
    "getTotalReadyReserves", 
    "logging", 
    "showBoostersActivation", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterCategory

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

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterCategory._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterCategory"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_initialize", 
    "getBoosterID", 
    "getIconId", 
    "getInDepot", 
    "getInDepotExpirableAmount", 
    "getInactivationTime", 
    "getIsExpiringSoon", 
    "getIsNew", 
    "getIsPremium", 
    "getMaxBonus", 
    "getMinBonus", 
    "getNextExpirationAmount", 
    "getNextExpirationTime", 
    "getPriceType", 
    "getReserveKind", 
    "getReserveType", 
    "getState", 
    "getTotalDuration", 
    "getWillExpireAfter", 
    "price", 
    "setBoosterID", 
    "setIconId", 
    "setInDepot", 
    "setInDepotExpirableAmount", 
    "setInactivationTime", 
    "setIsExpiringSoon", 
    "setIsNew", 
    "setIsPremium", 
    "setMaxBonus", 
    "setMinBonus", 
    "setNextExpirationAmount", 
    "setNextExpirationTime", 
    "setReserveKind", 
    "setReserveType", 
    "setState", 
    "setTotalDuration", 
    "setWillExpireAfter"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getBoosterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getIconId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getInDepot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getInDepotExpirableAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getInactivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getIsExpiringSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getIsPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Store and Purchases

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getMaxBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getMinBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getNextExpirationAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getNextExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getReserveKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getReserveType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getTotalDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getWillExpireAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setBoosterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setIconId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setInDepot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setInDepotExpirableAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setInactivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setIsExpiringSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setIsPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Store and Purchases

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setMaxBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setMinBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setNextExpirationAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setNextExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setReserveKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setReserveType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setTotalDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setWillExpireAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController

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

### gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.getExpirableBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.isGameModeSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Entities and Components

### gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components

### gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.setCardHintSeenFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.shouldShowOnBoardingCardHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache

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

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController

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

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Security and Validation

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView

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

### gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._canAddEmptySection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._isInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.R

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

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel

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

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getDisabledCategories

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getDisabledCategoriesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getExpiringReserveWillExpireSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getIsClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

**Additional Topics:** Clans and Team Play, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getReservesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getTotalLimitedReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getTotalReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setDisabledCategories

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setExpiringReserveWillExpireSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setIsClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

**Additional Topics:** Clans and Team Play, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setTotalLimitedReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setTotalReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter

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

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._ReservesEntryPointPresenter__openBoosterNavigation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateClanReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent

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

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.page.reserves_entry_point_presenter.addDisabledCategories

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modelArray, controller)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.addToReserveArrayByCategory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.getActiveBoosters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.getNearestExpiryTimeForToday

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.getTotalLimitedReserves

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.getTotalReadyReserves

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.reserves_entry_point_presenter.showBoostersActivation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.invalidate (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.addListener (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getAccountProfile (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.requestUsers (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getClanCommonData (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.stop (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getClanDbID (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.isLoggedOn (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.fini (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.sendRequest (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.login (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.removeListener (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getLimits (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getClanDossier (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.resyncLogin (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getWebRequester (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_PROPERTY** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.isStarted (Runtime property descriptor)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.start (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.init (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.changeState (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getStateID (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.onStateUpdated (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.page.reserves_entry_point_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.isGameModeSupported (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.getExpirableBoosters (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.shouldShowOnBoardingCardHint (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.setCardHintSeenFor (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.selectRandomBattle (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._update (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._canAddEmptySection (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._isInClan (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getTotalReserves (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setIsClanMember (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getReserves (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setDisabledCategories (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getIsClanMember (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setTotalLimitedReserves (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setExpiringReserveWillExpireSoon (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getTotalLimitedReserves (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setTotalReserves (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getReservesType (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getDisabledCategories (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setReserves (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getExpiringReserveWillExpireSoon (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getDisabledCategoriesType (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateClanReserves (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._ReservesEntryPointPresenter__openBoosterNavigation (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterCategory - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterCategory - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterCategory._member_type_ (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.page.reserves_entry_point_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setReserveKind (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getReserveKind (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setInDepotExpirableAmount (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getInDepotExpirableAmount (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getMaxBonus (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setTotalDuration (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getIsPremium (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setIconId (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getIconId (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setWillExpireAfter (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getTotalDuration (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setIsNew (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setBoosterID (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getWillExpireAfter (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getInDepot (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getIsNew (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setInactivationTime (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setState (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setNextExpirationAmount (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getState (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getInactivationTime (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setIsExpiringSoon (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_PROPERTY** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.price (Runtime property descriptor)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getNextExpirationAmount (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getIsExpiringSoon (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setReserveType (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setNextExpirationTime (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getMinBonus (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getNextExpirationTime (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setMaxBonus (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getReserveType (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setIsPremium (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getBoosterID (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setMinBonus (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setInDepot (Runtime class dictionary)