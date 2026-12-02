# comp7_light.gui.impl.lobby.alert_message_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.alert_message_presenter
- **Objects:** 58
- **Updated:** 2026-12-02 10:58:40

## Objects

### comp7_light.gui.impl.lobby.alert_message_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/alert_message_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AlertMessageModel", 
    "AlertMessagePresenter", 
    "IComp7LightController", 
    "State", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "event_dispatcher"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessageModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getState", 
    "onClick", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessageModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessageModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessageModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_AlertMessagePresenter__comp7LightController", 
    "_AlertMessagePresenter__getAlertState", 
    "_AlertMessagePresenter__onClick", 
    "_AlertMessagePresenter__updateAlertData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__getAlertState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__updateAlertData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases, Vehicles

### comp7_light.gui.impl.lobby.alert_message_presenter.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CEASEFIREAVAILABLE", 
    "CEASEFIREUNAVAILABLE", 
    "MODEOFFLINE", 
    "NONE", 
    "NOVEHICLES", 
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

### comp7_light.gui.impl.lobby.alert_message_presenter.State._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.State"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent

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

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

## Relationships

- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._initChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent.dependencies (Runtime property descriptor)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._setChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._registerChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._constructChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent.prepare (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._getRoot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent.dependents (Runtime property descriptor)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._getChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.alert_message_presenter.State - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.alert_message_presenter.State - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.State._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__onClick (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._getCallbacks (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__getAlertState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__updateAlertData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessageModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessageModel.getState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessageModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.AlertMessageModel.setState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter - **IMPORTS** -> comp7_light.gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.alert_message_presenter.IComp7LightController.getRoleEquipment (Runtime class dictionary)