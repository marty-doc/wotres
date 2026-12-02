# holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover
- **Objects:** 115
- **Updated:** 2026-12-02 11:19:26

## Objects

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/select_vehicle_for_discount_popover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ApplyVehicleDiscountProcessor", 
    "CACHE_SYNC_REASON", 
    "DiscountPopoverModel", 
    "DiscountVehicleCardTooltip", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS", 
    "IItemsCache", 
    "NotificationPriorityLevel", 
    "R", 
    "REQ_CRITERIA", 
    "SelectVehicleForDiscountPopover", 
    "SystemMessages", 
    "VariadicDiscount", 
    "ViewComponent", 
    "absolute_import", 
    "backport", 
    "decorators", 
    "dependency", 
    "getTypeOfCompactDescr", 
    "json", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_CUSTOM_ERRORS_MAP", 
    "_errorHandler", 
    "_festivityFactory", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getDiscount", 
    "getLevel", 
    "getNationsOrder", 
    "getNationsOrderType", 
    "getVehicles", 
    "getVehiclesType", 
    "onSelectVehicle", 
    "onSetVariadicID", 
    "setDiscount", 
    "setLevel", 
    "setNationsOrder", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getNationsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getNationsOrderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getVehiclesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.setDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.setNationsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.setVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_DiscountVehicleCardTooltip__fillVehiclesList", 
    "_DiscountVehicleCardTooltip__getCard", 
    "_DiscountVehicleCardTooltip__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip._DiscountVehicleCardTooltip__fillVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD, vehiclesList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip._DiscountVehicleCardTooltip__getCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.NotificationPriorityLevel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SelectVehicleForDiscountPopover__itemsCache", 
    "_SelectVehicleForDiscountPopover__onResync", 
    "_SelectVehicleForDiscountPopover__onSelectVehicle", 
    "_SelectVehicleForDiscountPopover__onSetVariadicID", 
    "_SelectVehicleForDiscountPopover__setItem", 
    "_SelectVehicleForDiscountPopover__updateData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onSetVariadicID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._toModelItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_VariadicDiscount__getVehicleDiscounts", 
    "_itemsCache", 
    "getDiscountValue", 
    "getID", 
    "getSelectedVehicle", 
    "getTankLevel", 
    "getVehiclesByDiscount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount._VariadicDiscount__getVehicleDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getDiscountValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getTankLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getVehiclesByDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent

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

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.getTypeOfCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getSelectedVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount._VariadicDiscount__getVehicleDiscounts (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getVehiclesByDiscount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getTankLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getDiscountValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor._request (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__setItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onSelectVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__updateData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onSetVariadicID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onResync (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._toModelItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip._DiscountVehicleCardTooltip__getCard (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip._DiscountVehicleCardTooltip__fillVehiclesList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover - **IMPORTS** -> json (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.NotificationPriorityLevel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.NONE (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.SHELL (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.SECRET (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.BADGE (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.ALL (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getNationsOrderType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.setVehicles (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.setLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getVehicles (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.setNationsOrder (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getVehiclesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.setDiscount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getNationsOrder (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getDiscount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel._initialize (Runtime class dictionary)