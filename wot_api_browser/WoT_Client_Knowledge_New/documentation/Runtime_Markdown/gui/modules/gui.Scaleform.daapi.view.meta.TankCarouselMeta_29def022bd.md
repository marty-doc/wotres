# gui.Scaleform.daapi.view.meta.TankCarouselMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.TankCarouselMeta
- **Objects:** 53
- **Updated:** 2026-12-02 11:03:14

## Objects

### gui.Scaleform.daapi.view.meta.TankCarouselMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/TankCarouselMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CarouselEnvironment", 
    "TankCarouselMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_CAROUSEL_FILTERS", 
    "_CarouselEnvironment__battleSession", 
    "_CarouselEnvironment__onCacheResync", 
    "_CarouselEnvironment__onCurrentVehicleChanged", 
    "_CarouselEnvironment__onVehicleBecomeElite", 
    "_CarouselEnvironment__onVehicleClientStateChanged", 
    "_CarouselEnvironment__updateClanLocks", 
    "_CarouselEnvironment__updateEpicSeasonRent", 
    "_CarouselEnvironment__updateIgrType", 
    "_CarouselEnvironment__updateRankedBonusBattles", 
    "_CarouselEnvironment__updateRent", 
    "_DISABLED_FILTERS", 
    "_callPopoverCallback", 
    "_dispose", 
    "_getFilters", 
    "_initDataProvider", 
    "_makeFilterVO", 
    "_onCarouselSettingsChange", 
    "_onConfigModelUpdated", 
    "_onServerSettingChanged", 
    "_populate", 
    "applyFilter", 
    "blinkCounter", 
    "clanLock", 
    "epicController", 
    "filter", 
    "formatCountVehicles", 
    "getCurrentVehiclesCount", 
    "getTotalVehiclesCount", 
    "hasEventVehicles", 
    "hasRentedVehicles", 
    "igrCtrl", 
    "itemsCache", 
    "lobbyContext", 
    "onDequeued", 
    "onEnqueued", 
    "onPlayerStateChanged", 
    "onPrbEntitySwitched", 
    "onUnitAutoSearchFinished", 
    "onUnitAutoSearchStarted", 
    "onUnitPlayerStateChanged", 
    "rankedController", 
    "rentals", 
    "resetFilters", 
    "selectVehicle", 
    "setPopoverCallback", 
    "settingsCore", 
    "updateAvailability", 
    "updateHotFilters", 
    "updateVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CarouselEnvironmentMeta.CarouselEnvironmentMeta", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
  ]
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCurrentVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleBecomeElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleClientStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateClanLocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles, isFull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateEpicSeasonRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateIgrType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roomType, xpFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRankedBonusBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._callPopoverCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._getFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._initDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._makeFilterVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterID, contexts, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._onCarouselSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.applyFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.blinkCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.formatCountVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.getCurrentVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.getTotalVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.hasEventVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.hasRentedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onUnitAutoSearchFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onUnitAutoSearchStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.resetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.setPopoverCallback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.updateAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.updateHotFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.updateVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "as_rowCountS", 
    "as_scrollToSlotS", 
    "as_setSmallDoubleCarouselS", 
    "as_useExtendedCarouselS", 
    "buyRentPromotion", 
    "buySlot", 
    "buyTank", 
    "getCarouselAlias", 
    "restoreTank", 
    "selectTelecomRentalVehicle", 
    "setFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
  ]
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.as_rowCountS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.as_scrollToSlotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.as_setSmallDoubleCarouselS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.as_useExtendedCarouselS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.buyRentPromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.buySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.buyTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.getCarouselAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.restoreTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.selectTelecomRentalVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta - **INHERITS** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.buyRentPromotion (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.buySlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.as_setSmallDoubleCarouselS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.selectTelecomRentalVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.getCarouselAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.buyTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.restoreTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.as_scrollToSlotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.as_useExtendedCarouselS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.as_rowCountS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **INHERITS** -> gui.Scaleform.daapi.view.meta.CarouselEnvironmentMeta.CarouselEnvironmentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **INHERITS** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.hasEventVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.getCurrentVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._initDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.formatCountVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleClientStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.blinkCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleBecomeElite (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onUnitAutoSearchStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCurrentVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateIgrType (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRankedBonusBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onUnitAutoSearchFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._callPopoverCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._makeFilterVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.setPopoverCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.updateHotFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.hasRentedVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.selectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateClanLocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onEnqueued (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.getTotalVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.updateAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateEpicSeasonRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._onCarouselSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._getFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._onConfigModelUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onDequeued (Runtime class dictionary)