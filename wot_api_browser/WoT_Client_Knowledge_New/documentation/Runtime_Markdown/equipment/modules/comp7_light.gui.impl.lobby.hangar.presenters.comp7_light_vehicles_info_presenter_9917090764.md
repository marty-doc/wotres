# comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter
- **Objects:** 27
- **Updated:** 2026-12-02 10:58:43

## Objects

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/hangar/presenters/comp7_light_vehicles_info_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Comp7CoreVehiclesInfoPresenter", 
    "Comp7LightVehiclesInfoPresenter", 
    "IComp7LightController", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter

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
    "_modeController", 
    "_toModelItem"
  ], 
  "bases": [
    "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter._toModelItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7LightVehiclesInfoPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7LightVehiclesInfoPresenter__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_modeController"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7LightVehiclesInfoPresenter._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7LightVehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Store and Purchases

## Relationships

- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7LightVehiclesInfoPresenter - **INHERITS** -> comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7LightVehiclesInfoPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7LightVehiclesInfoPresenter._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter - **INHERITS** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter._toModelItem (Runtime class dictionary)