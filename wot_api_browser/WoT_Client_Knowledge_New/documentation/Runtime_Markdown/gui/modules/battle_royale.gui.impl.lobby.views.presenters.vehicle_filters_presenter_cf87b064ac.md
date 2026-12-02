# battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter
- **Objects:** 60
- **Updated:** 2026-12-02 10:57:45

## Objects

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicle_filters_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BattleRoyaleVehicleFiltersPresenter", 
    "BigWorld", 
    "GUI_NATIONS", 
    "ISettingsCore", 
    "VehiclesFilterModel", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "settings_constants", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_BattleRoyaleVehicleFiltersPresenter__onCarouselSettingsChange", 
    "_BattleRoyaleVehicleFiltersPresenter__readSettings", 
    "_BattleRoyaleVehicleFiltersPresenter__settingsCore", 
    "_BattleRoyaleVehicleFiltersPresenter__updateCarousel", 
    "_BattleRoyaleVehicleFiltersPresenter__updateModel", 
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

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__onCarouselSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__readSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__updateCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getCarouselRowCount", 
    "getNationsOrder", 
    "getNationsOrderType", 
    "setCarouselRowCount", 
    "setNationsOrder"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel.getCarouselRowCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel.getNationsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel.getNationsOrderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel.setCarouselRowCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel.setNationsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent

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

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent"
}

## Relationships

- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__onCarouselSettingsChange (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__updateModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__updateCarousel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__readSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.BattleRoyaleVehicleFiltersPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.clearStorages (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.isReady (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.revertSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.applySetting (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.applyStorages (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.interfaceScale (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.packSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.isSettingChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.serverSettings (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.previewSetting (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.getSetting (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.getApplyMethod (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.storages (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.options (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.applySettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ISettingsCore.confirmChanges (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel.setCarouselRowCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel.getNationsOrderType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel.getCarouselRowCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel.setNationsOrder (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.VehiclesFilterModel.getNationsOrder (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.presenters.vehicle_filters_presenter - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)