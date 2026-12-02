# comp7_light.gui.impl.lobby.season_modifier_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.season_modifier_presenter
- **Objects:** 58
- **Updated:** 2026-12-02 10:58:45

## Objects

### comp7_light.gui.impl.lobby.season_modifier_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/season_modifier_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMP7_LIGHT_SEASON_MODIFIERS_DOMAIN", 
    "Comp7LightModifiersDomainTooltipView", 
    "IComp7LightController", 
    "R", 
    "SeasonModifierModel", 
    "SeasonModifierPresenter", 
    "ViewComponent", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.COMP7_LIGHT_SEASON_MODIFIERS_DOMAIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7LightSeasonModifiers

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.Comp7LightModifiersDomainTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7LightModifiersDomainTooltipView__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.Comp7LightModifiersDomainTooltipView.getModifiersDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.Comp7LightModifiersDomainTooltipView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController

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

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases, Vehicles

### comp7_light.gui.impl.lobby.season_modifier_presenter.R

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

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getEnabled", 
    "setEnabled"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel.getEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_SeasonModifierPresenter__comp7LightController", 
    "_SeasonModifierPresenter__updateData", 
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

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter._SeasonModifierPresenter__updateData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent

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

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

## Relationships

- comp7_light.gui.impl.lobby.season_modifier_presenter.Comp7LightModifiersDomainTooltipView - **INHERITS** -> battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView (Runtime class __bases__)
- comp7_light.gui.impl.lobby.season_modifier_presenter.Comp7LightModifiersDomainTooltipView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.Comp7LightModifiersDomainTooltipView.getModifiersDataProvider (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter._SeasonModifierPresenter__updateData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._initChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.dependencies (Runtime property descriptor)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._setChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._registerChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._constructChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.prepare (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._getRoot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.dependents (Runtime property descriptor)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._getChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel.setEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel.getEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getRoleEquipment (Runtime class dictionary)