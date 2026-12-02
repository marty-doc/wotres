# comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view
- **Objects:** 42
- **Updated:** 2026-12-02 10:58:45

## Objects

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/comp7_light_modifiers_domain_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMP7_LIGHT_SEASON_MODIFIERS_DOMAIN", 
    "Comp7LightModifiersDataProvider", 
    "Comp7LightModifiersDomainTooltipView", 
    "GameplayImpact", 
    "IComp7LightController", 
    "ModifiersDataProvider", 
    "ModifiersDomainTooltipView", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.COMP7_LIGHT_SEASON_MODIFIERS_DOMAIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7LightSeasonModifiers

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_readClientDomain", 
    "isHiddenModifier"
  ], 
  "bases": [
    "battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider._readClientDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider"
}

**Additional Topics:** User Interface, Client-Server Communication

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider.isHiddenModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDomainTooltipView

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

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDomainTooltipView.getModifiersDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDomainTooltipView"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.GameplayImpact

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "HIDDEN", 
    "ID_TO_NAME", 
    "NAMES", 
    "NAME_TO_ID", 
    "NEGATIVE", 
    "POSITIVE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController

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

**Additional Topics:** User Interface, Entities and Components

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

**Additional Topics:** User Interface, Entities and Components, Store and Purchases, Vehicles

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ModifiersDataProvider__domains", 
    "_ModifiersDataProvider__modifiers", 
    "_ModifiersDataProvider__modifiersByDomain", 
    "_readClientDomain", 
    "getDomainModifiers", 
    "getDomains", 
    "getModifiers", 
    "isHiddenModifier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider._readClientDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider"
}

**Additional Topics:** User Interface, Client-Server Communication

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider.getDomainModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, domain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider.getDomains

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider.getModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider.isHiddenModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ModifiersDomainTooltipView__invalidateModifiers", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_invalidateSubModes", 
    "_modifiersDomain", 
    "_onLoading", 
    "getModifiersDataProvider", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView._ModifiersDomainTooltipView__invalidateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface, Security and Validation

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView._invalidateSubModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Security and Validation

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView.getModifiersDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

## Relationships

- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider - **INHERITS** -> battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider.isHiddenModifier (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider._readClientDomain (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDomainTooltipView - **INHERITS** -> battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDomainTooltipView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDomainTooltipView.getModifiersDataProvider (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView._invalidateSubModes (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView._ModifiersDomainTooltipView__invalidateModifiers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView.getModifiersDataProvider (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider.getDomains (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider.getModifiers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider.isHiddenModifier (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider.getDomainModifiers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider._readClientDomain (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.GameplayImpact - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getRoleEquipment (Runtime class dictionary)