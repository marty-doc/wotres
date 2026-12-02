# frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter
- **Objects:** 34
- **Updated:** 2026-12-02 10:59:12

## Objects

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/presenters/fl_vehicle_inventory_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "FLCarouselVehicleTooltipView", 
    "FLVehicleInventoryPresenter", 
    "R", 
    "VehicleInventoryPresenter", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getBpProgression", 
    "_getDailyXPFactor", 
    "_getIsBpEntityValid"
  ], 
  "bases": [
    "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView._getBpProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView._getDailyXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView._getIsBpEntityValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsBpEntityValid", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_inventory_presenter.VehicleInventoryPresenter"
  ]
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter._getIsBpEntityValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_VehicleInventoryPresenter__battlePass", 
    "_VehicleInventoryPresenter__getCurrentArenaBonusType", 
    "_VehicleInventoryPresenter__getTelecomRentStatus", 
    "_VehicleInventoryPresenter__invalidateSelectedVehicle", 
    "_VehicleInventoryPresenter__isTelecomRentalsEnabled", 
    "_VehicleInventoryPresenter__lobbyContext", 
    "_VehicleInventoryPresenter__onBattlePassSettingsChanged", 
    "_VehicleInventoryPresenter__onBuySlot", 
    "_VehicleInventoryPresenter__onCacheResync", 
    "_VehicleInventoryPresenter__onGoBuyVehicle", 
    "_VehicleInventoryPresenter__onGoRecoverVehicle", 
    "_VehicleInventoryPresenter__onSelectVehicle", 
    "_VehicleInventoryPresenter__onTelecomPendingRentChanged", 
    "_VehicleInventoryPresenter__onTokensUpdated", 
    "_VehicleInventoryPresenter__onVehicleChanged", 
    "_VehicleInventoryPresenter__updateModel", 
    "_VehicleInventoryPresenter__updateSelectedModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_autoSelectVehicle", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getIsBpEntityValid", 
    "_itemsCache", 
    "_onLoading", 
    "createToolTipContent", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__getCurrentArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__getTelecomRentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__invalidateSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__isTelecomRentalsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onBattlePassSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onBuySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoBuyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoRecoverVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onTelecomPendingRentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__updateSelectedModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._autoSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._getIsBpEntityValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

## Relationships

- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__isTelecomRentalsEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._getIsBpEntityValid (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._getCallbacks (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onCacheResync (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onBattlePassSettingsChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onTokensUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onVehicleChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__getTelecomRentStatus (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoBuyVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onSelectVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._autoSelectVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__updateSelectedModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__getCurrentArenaBonusType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoRecoverVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onTelecomPendingRentChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onBuySlot (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter.onPrbEntitySwitched (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__invalidateSelectedVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_inventory_presenter.VehicleInventoryPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter._getIsBpEntityValid (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView - **INHERITS** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView._getIsBpEntityValid (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView._getBpProgression (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView._getDailyXPFactor (Runtime class dictionary)