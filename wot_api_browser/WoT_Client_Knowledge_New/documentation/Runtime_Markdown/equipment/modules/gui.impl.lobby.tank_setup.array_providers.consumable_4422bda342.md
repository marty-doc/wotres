# gui.impl.lobby.tank_setup.array_providers.consumable

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.array_providers.consumable
- **Objects:** 83
- **Updated:** 2026-12-02 11:13:23

## Objects

### gui.impl.lobby.tank_setup.array_providers.consumable

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/array_providers/consumable.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CLOSE_TAG", 
    "ConsumableDeviceProvider", 
    "ConsumableSlotModel", 
    "GUI_ITEM_TYPE", 
    "ItemHighlightTypes", 
    "OPEN_TAG", 
    "R", 
    "REQ_CRITERIA", 
    "VehicleBaseArrayProvider", 
    "backport", 
    "formatValueToColorTag"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.CLOSE_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{whiteSpanish_close}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ConsumableDeviceProvider__fillDescription", 
    "_fillHighlights", 
    "_getEquipment", 
    "_getItemCriteria", 
    "_getItemTypeID", 
    "_mayInstall", 
    "createSlot", 
    "getItemViewModel", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._ConsumableDeviceProvider__fillDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._fillHighlights

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._getEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider.getItemViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getIsBuiltIn", 
    "getIsBuyMoreDisabled", 
    "getItemName", 
    "setDescription", 
    "setIsBuiltIn", 
    "setIsBuyMoreDisabled", 
    "setItemName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.getIsBuiltIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.getIsBuyMoreDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.getItemName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.setIsBuiltIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.setIsBuyMoreDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.setItemName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.ItemHighlightTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_REPLACE", 
    "BUILT_IN_EQUIPMENT", 
    "EMPTY", 
    "EQUIPMENT_PLUS", 
    "INCOMPATIBLE_EQUIPMENT", 
    "MODERNIZED", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "OPTIONAL_DEVICE", 
    "POST_PROGRESSION_MODIFICATION", 
    "PROGRESSION_STYLE_UPGRADED", 
    "TROPHY", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.ItemHighlightTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ItemHighlightTypes"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.OPEN_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{whiteSpanish_open}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.R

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

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_VehicleBaseArrayProvider__hasUnfitItems", 
    "_fillBuyPrice", 
    "_fillBuyStatus", 
    "_fillStatus", 
    "_getCriteria", 
    "_getCurrentLayout", 
    "_getInstalledLayout", 
    "_getItemCriteria", 
    "_getSetupLayout", 
    "_getVehicle", 
    "_interactor", 
    "_isInstallAllowed", 
    "_mayInstall", 
    "createSlot", 
    "getItemsList", 
    "getUnfilteredItemsList", 
    "hasUnfitItems", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider"
  ]
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._fillBuyPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._fillBuyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, isInstalledOrMounted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._fillStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._isInstallAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.getItemsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.getUnfilteredItemsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.hasUnfitItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.consumable.formatValueToColorTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.array_providers.consumable.ItemHighlightTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.consumable.ItemHighlightTypes - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.setIsBuiltIn (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.getItemName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.getIsBuiltIn (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.getIsBuyMoreDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.setIsBuyMoreDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.setItemName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._getEquipment (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._fillHighlights (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._mayInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._getItemTypeID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._ConsumableDeviceProvider__fillDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.getItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._fillBuyStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._isInstallAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._fillBuyPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._fillStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.hasUnfitItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._mayInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.getUnfilteredItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.BOOSTER (Runtime class dictionary)