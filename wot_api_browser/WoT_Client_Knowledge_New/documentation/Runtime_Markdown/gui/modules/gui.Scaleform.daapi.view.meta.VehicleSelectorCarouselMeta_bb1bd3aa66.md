# gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta
- **Objects:** 43
- **Updated:** 2026-12-02 11:03:19

## Objects

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectorCarouselMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CarouselEnvironment", 
    "VehicleSelectorCarouselMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment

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

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCurrentVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleBecomeElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleClientStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateClanLocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles, isFull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateEpicSeasonRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateIgrType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roomType, xpFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRankedBonusBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._callPopoverCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._getFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._initDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._makeFilterVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterID, contexts, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._onCarouselSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.applyFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.blinkCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.formatCountVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.getCurrentVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.getTotalVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.hasEventVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.hasRentedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onUnitAutoSearchFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onUnitAutoSearchStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.resetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.setPopoverCallback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.updateAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.updateHotFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.updateVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.VehicleSelectorCarouselMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "setFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.VehicleSelectorCarouselMeta.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, selected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.VehicleSelectorCarouselMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.VehicleSelectorCarouselMeta - **INHERITS** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.VehicleSelectorCarouselMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.VehicleSelectorCarouselMeta.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **INHERITS** -> gui.Scaleform.daapi.view.meta.CarouselEnvironmentMeta.CarouselEnvironmentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **INHERITS** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.hasEventVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.getCurrentVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._initDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.formatCountVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleClientStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.blinkCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleBecomeElite (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onUnitAutoSearchStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCurrentVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateIgrType (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRankedBonusBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onUnitAutoSearchFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._callPopoverCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._makeFilterVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.setPopoverCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.updateHotFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.hasRentedVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.selectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateClanLocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onEnqueued (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.getTotalVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.updateAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateEpicSeasonRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._onCarouselSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._getFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._onConfigModelUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onDequeued (Runtime class dictionary)