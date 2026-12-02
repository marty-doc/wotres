# gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment
- **Objects:** 43
- **Updated:** 2026-12-02 11:02:07

## Objects

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/storage_carousel_environment.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ICarouselEnvironment", 
    "IGlobalListener", 
    "StorageCarouselEnvironment", 
    "StorageCarouselEnvironmentMeta", 
    "TANK_CAROUSEL_FILTER", 
    "_SEARCH_INPUT_MAX_CHARS", 
    "_ms", 
    "absolute_import", 
    "formatCountString", 
    "makeTooltip", 
    "shared_events", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "applyFilter", 
    "blinkCounter", 
    "filter", 
    "formatCountVehicles", 
    "getCustomParams", 
    "hasCustomization", 
    "hasEventVehicles", 
    "hasRentedVehicles", 
    "hasRoles", 
    "setPopoverCallback", 
    "setRowCount", 
    "updateHotFilters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.applyFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.blinkCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.formatCountVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.getCustomParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.hasCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.hasEventVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.hasRentedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.hasRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.setPopoverCallback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.setRowCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.updateHotFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "applyFilter", 
    "blinkCounter", 
    "changeSearchNameVehicle", 
    "clear", 
    "filter", 
    "formatCountVehicles", 
    "resetFilter", 
    "setDataProvider", 
    "showItemInfo", 
    "updateCounter", 
    "updateSearchInput"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.Scaleform.daapi.view.meta.StorageCarouselEnvironmentMeta.StorageCarouselEnvironmentMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.applyFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.blinkCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.changeSearchNameVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inputText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.formatCountVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.resetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.setDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.showItemInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.updateCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.updateSearchInput

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_updateCounterS", 
    "as_updateSearchS", 
    "changeSearchNameVehicle", 
    "resetFilter", 
    "showItemInfo"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta.as_updateCounterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shouldShow, displayString, isZeroCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta.as_updateSearchS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, searchInputLabel, searchInputName, searchInputTooltip, searchInputMaxChars)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta.changeSearchNameVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inputText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta.resetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta.showItemInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.TANK_CAROUSEL_FILTER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 91, 
  "attribute_names": [
    "CHECKBOX_INVENTORY", 
    "INFOTIP_COUNTER", 
    "INFOTIP_EVENT", 
    "INFOTIP_HEADER_DESCRIPTION", 
    "INFOTIP_HEADER_TITLE", 
    "INFOTIP_LEVELS", 
    "INFOTIP_NATIONS", 
    "INFOTIP_ONLY", 
    "INFOTIP_ONLY_ELITE", 
    "INFOTIP_ONLY_FAVORITE", 
    "INFOTIP_ONLY_PREMIUM", 
    "INFOTIP_RENT", 
    "INFOTIP_SEARCHNAMEVEHICLE", 
    "INFOTIP_VEHICLETYPES", 
    "POPOVER_CHECKBOX_BATTLEROYALE", 
    "POPOVER_CHECKBOX_ELITE", 
    "POPOVER_CHECKBOX_EVENT", 
    "POPOVER_CHECKBOX_FAVORITE", 
    "POPOVER_CHECKBOX_PREMIUM", 
    "POPOVER_CHECKBOX_RENTED", 
    "POPOVER_CHECKBOX_UNLOCK_AVAILABLE", 
    "POPOVER_COUNTER", 
    "POPOVER_LABEL_CUSTOMIZATION", 
    "POPOVER_LABEL_HIDDEN", 
    "POPOVER_LABEL_LEVELS", 
    "POPOVER_LABEL_NATIONS", 
    "POPOVER_LABEL_PROGRESSIONS", 
    "POPOVER_LABEL_ROLES_AT_SPG", 
    "POPOVER_LABEL_ROLES_ENUM", 
    "POPOVER_LABEL_ROLES_HEAVYTANK", 
    "POPOVER_LABEL_ROLES_LIGHTTANK", 
    "POPOVER_LABEL_ROLES_MEDIUMTANK", 
    "POPOVER_LABEL_SEARCHNAMEVEHICLE", 
    "POPOVER_LABEL_SPECIALS", 
    "POPOVER_LABEL_VEHICLEROLE", 
    "POPOVER_LABEL_VEHICLETYPES", 
    "POPOVER_TITLE", 
    "TOOLTIP_BATTLEROYALE_BODY", 
    "TOOLTIP_BATTLEROYALE_HEADER", 
    "TOOLTIP_BONUS_BODY", 
    "TOOLTIP_BONUS_HEADER", 
    "TOOLTIP_BROKEN_BODY", 
    "TOOLTIP_BROKEN_HEADER", 
    "TOOLTIP_CLANRENTED_BODY", 
    "TOOLTIP_CLANRENTED_HEADER", 
    "TOOLTIP_CRYSTALS_BODY", 
    "TOOLTIP_CRYSTALS_HEADER", 
    "TOOLTIP_CUSTOMIZATION_CANINSTALLATTACHMENTS_BODY", 
    "TOOLTIP_CUSTOMIZATION_OWN3DSTYLE_BODY", 
    "TOOLTIP_ELITE_BODY", 
    "TOOLTIP_ELITE_HEADER", 
    "TOOLTIP_EVENT_BODY", 
    "TOOLTIP_EVENT_HEADER", 
    "TOOLTIP_FAVORITE_BODY", 
    "TOOLTIP_FAVORITE_HEADER", 
    "TOOLTIP_FREEXPRESERVE_BODY", 
    "TOOLTIP_FREEXPRESERVE_HEADER", 
    "TOOLTIP_GAMEMODE_BODY", 
    "TOOLTIP_GAMEMODE_HEADER", 
    "TOOLTIP_IGR_BODY", 
    "TOOLTIP_IGR_HEADER", 
    "TOOLTIP_INVENTORY", 
    "TOOLTIP_INVENTORY_BODY", 
    "TOOLTIP_INVENTORY_HEADER", 
    "TOOLTIP_ISCOMMONPROGRESSION_BODY", 
    "TOOLTIP_ISCOMMONPROGRESSION_HEADER", 
    "TOOLTIP_ISCOMPETITIVEPROGRESSION_BODY", 
    "TOOLTIP_ISCOMPETITIVEPROGRESSION_HEADER", 
    "TOOLTIP_NATIONS_BODY", 
    "TOOLTIP_PARAMS", 
    "TOOLTIP_PARAMS_BODY", 
    "TOOLTIP_PARAMS_HEADER", 
    "TOOLTIP_PREMIUM_BODY", 
    "TOOLTIP_PREMIUM_HEADER", 
    "TOOLTIP_RANKED_BODY", 
    "TOOLTIP_RANKED_HEADER", 
    "TOOLTIP_RENTED_BODY", 
    "TOOLTIP_RENTED_HEADER", 
    "TOOLTIP_ROLE_BODY", 
    "TOOLTIP_RTSBATTLES_BODY", 
    "TOOLTIP_RTSBATTLES_HEADER", 
    "TOOLTIP_SEARCHINPUT_BODY", 
    "TOOLTIP_SEARCHINPUT_HEADER", 
    "TOOLTIP_TOGGLESWITCHCAROUSEL_BODY", 
    "TOOLTIP_TOGGLESWITCHCAROUSEL_HEADER", 
    "TOOLTIP_VEHICLETYPES_BODY", 
    "getRolesLabel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.TANK_CAROUSEL_FILTER.getRolesLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.TANK_CAROUSEL_FILTER"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment._SEARCH_INPUT_MAX_CHARS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.formatCountString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currentVehiclesCount, totalVehiclesCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta.changeSearchNameVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta.showItemInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta.as_updateSearchS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta.resetFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironmentMeta.as_updateCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment - **INHERITS** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment - **INHERITS** -> gui.Scaleform.daapi.view.meta.StorageCarouselEnvironmentMeta.StorageCarouselEnvironmentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.updateSearchInput (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.formatCountVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.changeSearchNameVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.resetFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.showItemInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.blinkCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.updateCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment.setDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.hasEventVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.hasRentedVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.getCustomParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.formatCountVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.setRowCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.hasRoles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.blinkCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.setPopoverCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.updateHotFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.ICarouselEnvironment.hasCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.TANK_CAROUSEL_FILTER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.TANK_CAROUSEL_FILTER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.TANK_CAROUSEL_FILTER.getRolesLabel (Runtime class dictionary)