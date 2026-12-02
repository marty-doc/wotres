# frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta
- **Objects:** 46
- **Updated:** 2026-12-02 10:59:05

## Objects

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/BattleTankCarouselMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BattleTankCarouselMeta", 
    "CarouselEnvironment"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_scrollToSlotS", 
    "as_useExtendedCarouselS", 
    "resetPlaylistAndFilters", 
    "setFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.as_scrollToSlotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.as_useExtendedCarouselS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.resetPlaylistAndFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment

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

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCurrentVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleBecomeElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleClientStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateClanLocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles, isFull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateEpicSeasonRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateIgrType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roomType, xpFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRankedBonusBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._callPopoverCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._getFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._initDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._makeFilterVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterID, contexts, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._onCarouselSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.applyFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.blinkCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.formatCountVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.getCurrentVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.getTotalVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.hasEventVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.hasRentedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onUnitAutoSearchFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onUnitAutoSearchStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.resetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.setPopoverCallback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.updateAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.updateHotFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.updateVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

**Additional Topics:** Vehicles

## Relationships

- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta - **INHERITS** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.as_useExtendedCarouselS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.resetPlaylistAndFilters (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.as_scrollToSlotS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.setFilter (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **INHERITS** -> gui.Scaleform.daapi.view.meta.CarouselEnvironmentMeta.CarouselEnvironmentMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **INHERITS** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.hasEventVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.getCurrentVehiclesCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._initDataProvider (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.formatCountVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleClientStateChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.blinkCounter (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleBecomeElite (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onUnitAutoSearchStarted (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCurrentVehicleChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateIgrType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRankedBonusBattles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onUnitAutoSearchFinished (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._callPopoverCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._makeFilterVO (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.setPopoverCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.updateHotFilters (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._onServerSettingChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onUnitPlayerStateChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.hasRentedVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.selectVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.resetFilters (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateClanLocks (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onEnqueued (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onPlayerStateChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onPrbEntitySwitched (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.applyFilter (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.getTotalVehiclesCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.updateAvailability (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateEpicSeasonRent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._onCarouselSettingsChange (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCacheResync (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.updateVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.filter (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._getFilters (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._onConfigModelUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onDequeued (Runtime class dictionary)