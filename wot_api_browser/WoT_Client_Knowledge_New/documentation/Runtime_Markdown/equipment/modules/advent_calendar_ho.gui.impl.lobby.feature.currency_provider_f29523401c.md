# advent_calendar_ho.gui.impl.lobby.feature.currency_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar_ho.gui.impl.lobby.feature.currency_provider
- **Objects:** 80
- **Updated:** 2026-12-02 10:57:23

## Objects

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/currency_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ANY_RESOURCE", 
    "CurrencyProvider", 
    "HOCurrencyProvider", 
    "IHolidayOpsController", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.ANY_RESOURCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

anyResource

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_adventController", 
    "fini", 
    "getBalance", 
    "getCodes", 
    "getCurrencies", 
    "getCurrency", 
    "getMax", 
    "getMaxBalance", 
    "getPrimary", 
    "icon", 
    "init", 
    "isEnough", 
    "name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getCodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getCurrencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getMaxBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getPrimary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.isEnough

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_HOCurrencyProvider__onBalanceUpdated", 
    "_hoController", 
    "fini", 
    "getBalance", 
    "icon", 
    "init", 
    "name"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider._HOCurrencyProvider__onBalanceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController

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

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** User Interface, Animation, Entities and Components, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

## Relationships

- advent_calendar_ho.gui.impl.lobby.feature.currency_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.currency_provider.CurrencyProvider (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.name (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.icon (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.getBalance (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.fini (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.init (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider._HOCurrencyProvider__onBalanceUpdated (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isSuspended (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.serverSettings (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getLevel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isFinished (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.currencies (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.requester (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.convertResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.hangToy (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.isEnough (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.name (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getMaxBalance (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getBalance (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getCodes (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getCurrency (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.fini (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.init (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getPrimary (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getMax (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getCurrencies (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.icon (Runtime property descriptor)