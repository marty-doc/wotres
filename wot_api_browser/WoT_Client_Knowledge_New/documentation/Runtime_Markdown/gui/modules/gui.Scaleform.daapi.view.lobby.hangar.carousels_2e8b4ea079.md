# gui.Scaleform.daapi.view.lobby.hangar.carousels

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.carousels
- **Objects:** 45
- **Updated:** 2026-12-02 11:01:26

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.carousels

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BattlePassTankCarousel", 
    "EpicBattleTankCarousel", 
    "MapboxTankCarousel", 
    "RankedTankCarousel", 
    "TankCarousel", 
    "absolute_import", 
    "basic", 
    "battle_pass", 
    "carousel_helpers", 
    "epicBattle", 
    "mapbox", 
    "ranked"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassTankCarousel__onBattlePassSettingsChanged", 
    "_BattlePassTankCarousel__onPointsUpdated", 
    "_BattlePassTankCarousel__onViewLoaded", 
    "_battlePassController", 
    "_dispose", 
    "_getFiltersPopoverAlias", 
    "_populate", 
    "_updateFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel._BattlePassTankCarousel__onBattlePassSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel._BattlePassTankCarousel__onPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel._BattlePassTankCarousel__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel._getFiltersPopoverAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel._updateFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.EpicBattleTankCarousel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_DISABLED_FILTERS", 
    "_EpicBattleTankCarousel__epicController", 
    "_getInitialFilterVO", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.EpicBattleTankCarousel._getInitialFilterVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contexts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.EpicBattleTankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.EpicBattleTankCarousel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.EpicBattleTankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.MapboxTankCarousel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_MapboxTankCarousel__onServerSettingChanged", 
    "_onServerSettingChanged"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.MapboxTankCarousel._MapboxTankCarousel__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.MapboxTankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.MapboxTankCarousel._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.MapboxTankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.RankedTankCarousel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getFilters", 
    "_getInitialFilterVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.RankedTankCarousel._getFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.RankedTankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.RankedTankCarousel._getInitialFilterVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contexts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.RankedTankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_TankCarousel__onFittingUpdate", 
    "_TankCarousel__onInventoryUpdate", 
    "_TankCarousel__onServerSettingChanged", 
    "_TankCarousel__onViewLoaded", 
    "_dispose", 
    "_getFilters", 
    "_getFiltersPopoverAlias", 
    "_getFiltersVisible", 
    "_getInitialFilterVO", 
    "_onCarouselSettingsChange", 
    "_onServerSettingChanged", 
    "_populate", 
    "_updateDynamicFilters", 
    "buyRentPromotion", 
    "buySlot", 
    "buyTank", 
    "getCarouselAlias", 
    "hasCustomization", 
    "hasRoles", 
    "itemsCache", 
    "lobbyContext", 
    "restoreCtrl", 
    "restoreTank", 
    "selectTelecomRentalVehicle", 
    "setFilter", 
    "setRowCount", 
    "updateAvailability", 
    "updateParams", 
    "updateVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._TankCarousel__onFittingUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._TankCarousel__onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._TankCarousel__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._TankCarousel__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._getFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._getFiltersPopoverAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._getFiltersVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._getInitialFilterVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contexts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._onCarouselSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._updateDynamicFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.buyRentPromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.buySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.buyTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.getCarouselAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.hasCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.hasRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.restoreTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.selectTelecomRentalVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.setRowCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.updateAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.updateParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.updateVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel"
}

**Additional Topics:** Hangar and Garage, Vehicles

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.carousels.RankedTankCarousel - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.RankedTankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.RankedTankCarousel._getFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.RankedTankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.RankedTankCarousel._getInitialFilterVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.EpicBattleTankCarousel - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.EpicBattleTankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.EpicBattleTankCarousel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.EpicBattleTankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.EpicBattleTankCarousel._getInitialFilterVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel._BattlePassTankCarousel__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel._updateFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel._getFiltersPopoverAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel._BattlePassTankCarousel__onBattlePassSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.BattlePassTankCarousel._BattlePassTankCarousel__onPointsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousels - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **INHERITS** -> gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.buyRentPromotion (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.buySlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.restoreTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.buyTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._TankCarousel__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._getFiltersVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.hasRoles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._updateDynamicFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._TankCarousel__onFittingUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.updateParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.hasCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.updateAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.selectTelecomRentalVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.getCarouselAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._getInitialFilterVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._onCarouselSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._getFiltersPopoverAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._TankCarousel__onInventoryUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._getFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.setRowCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.TankCarousel._TankCarousel__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousels - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousels - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.MapboxTankCarousel - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.MapboxTankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.MapboxTankCarousel._MapboxTankCarousel__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.MapboxTankCarousel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.MapboxTankCarousel._onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle (Runtime module namespace reference)