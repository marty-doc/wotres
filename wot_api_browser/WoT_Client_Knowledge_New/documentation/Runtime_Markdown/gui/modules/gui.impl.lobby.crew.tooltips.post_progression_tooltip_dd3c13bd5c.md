# gui.impl.lobby.crew.tooltips.post_progression_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.tooltips.post_progression_tooltip
- **Objects:** 87
- **Updated:** 2026-12-02 11:11:35

## Objects

### gui.impl.lobby.crew.tooltips.post_progression_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/tooltips/post_progression_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "PostProgressionTooltip", 
    "PostProgressionTooltipModel", 
    "R", 
    "REQ_CRITERIA", 
    "ViewImpl", 
    "ViewSettings", 
    "crewBooksViewedCache", 
    "dependency", 
    "first"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.GUI_ITEM_TYPE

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_itemsCache", 
    "_onLoading", 
    "_tankmanID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getBookXp", 
    "getHasWarning", 
    "getProgressCurrent", 
    "getProgressMax", 
    "setBookXp", 
    "setHasWarning", 
    "setProgressCurrent", 
    "setProgressMax"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getBookXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getHasWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getProgressCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getProgressMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setBookXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setHasWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setProgressCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setProgressMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Crew and Skills, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.crewBooksViewedCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

## Relationships

- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setHasWarning (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setProgressMax (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getBookXp (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setBookXp (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getHasWarning (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setProgressCurrent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getProgressCurrent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getProgressMax (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)