# gui.veh_post_progression.models.modifications

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.veh_post_progression.models.modifications
- **Objects:** 135
- **Updated:** 2026-12-02 11:17:45

## Objects

### gui.veh_post_progression.models.modifications

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_post_progression/models/modifications.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "ACTION_TYPES", 
    "EXT_MONEY_UNDEFINED", 
    "EXT_MONEY_ZERO_CREDITS", 
    "Enum", 
    "ExtendedGuiItemEconomyCode", 
    "ExtendedMoney", 
    "FeatureModItem", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "IItemsCache", 
    "KPI", 
    "MultiModsItem", 
    "PAIR_TYPES", 
    "PostProgressionActionItem", 
    "PostProgressionActionState", 
    "PostProgressionActionTooltip", 
    "PurchaseCheckResult", 
    "PurchaseProvider", 
    "R", 
    "ROLESLOT_FEATURE", 
    "RoleSlotModItem", 
    "SimpleModItem", 
    "SlotCategories", 
    "VALID_CHECK_RESULT", 
    "_ACTION_RES_STUB", 
    "_ACTION_TYPE_TO_MODEL", 
    "_ActionByNameFactory", 
    "_ActionByTypeFactory", 
    "_IDX_TO_PAIR_TYPE", 
    "_NOT_PURCHASED_IDX", 
    "_PAIR_TYPE_TO_IDX", 
    "_STATE_TO_RESTRICTION", 
    "collectKpi", 
    "dependency", 
    "first", 
    "getActionModel", 
    "getPostProgressionPrice", 
    "typing", 
    "unique", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.ACTION_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.EXT_MONEY_UNDEFINED

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.EXT_MONEY_ZERO_CREDITS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.modifications.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.ExtendedGuiItemEconomyCode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMPOUND_PRICE", 
    "MOD_PERSISTENT", 
    "MULTI_NOT_EMPTY", 
    "MULTI_NOT_EXISTS", 
    "MULTI_NOT_PURCHASED", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_FREE_XP", 
    "NOT_ENOUGH_VEH_XP", 
    "NOT_ENOUGH_XP", 
    "STEP_LOCKED", 
    "STEP_RECIEVED", 
    "STEP_RESTRICTED", 
    "XP_COMPOUND_PRICE"
  ], 
  "bases": [
    "gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.modifications.ExtendedMoney

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.ExtendedMoney.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.ExtendedMoney.isXPCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.ExtendedMoney.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.ExtendedMoney.vehXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.ExtendedMoney.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.FeatureModItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_FeatureModItem__isDisabled", 
    "_getDefaultPrice", 
    "_getDefaultState", 
    "_getDefaultTooltip", 
    "getActiveID", 
    "isDisabled", 
    "isFeatureAction"
  ], 
  "bases": [
    "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.FeatureModItem._getDefaultPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.FeatureModItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.FeatureModItem._getDefaultState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.FeatureModItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.FeatureModItem._getDefaultTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.FeatureModItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.FeatureModItem.getActiveID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.FeatureModItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.FeatureModItem.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.FeatureModItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.FeatureModItem.isFeatureAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.FeatureModItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.modifications.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.KPI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.KPI.Name

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.KPI.Type

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.KPI.getDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.KPI.getLongDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.KPI.isDebuff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.KPI.isPositive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.KPI.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.KPI.situational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.KPI.specValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.KPI.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.KPI.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.KPI.vehicleTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.models.modifications.MultiModsItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_MultiModsItem__fillModifications", 
    "_MultiModsItem__getModificationByID", 
    "_MultiModsItem__getStateCheckResult", 
    "_MultiModsItem__idToIdx", 
    "_MultiModsItem__modifications", 
    "_MultiModsItem__purchasedIdx", 
    "_getDefaultPrice", 
    "_getDefaultState", 
    "_getDefaultTooltip", 
    "getActiveID", 
    "getInnerIdx", 
    "getInnerPairType", 
    "getKpi", 
    "getModificationByID", 
    "getPurchasedID", 
    "getPurchasedIdx", 
    "getPurchasedModification", 
    "getServerAction", 
    "isMultiAction", 
    "isPurchased", 
    "mayDiscardInner", 
    "mayPurchaseInner", 
    "mayPurchaseInnerWithExchange", 
    "modifications"
  ], 
  "bases": [
    "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.MultiModsItem._MultiModsItem__fillModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentStepID, descriptor, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.MultiModsItem._MultiModsItem__getModificationByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modificationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.MultiModsItem._MultiModsItem__getStateCheckResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modificationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.MultiModsItem._getDefaultPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.MultiModsItem._getDefaultState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.MultiModsItem._getDefaultTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.MultiModsItem.getActiveID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.MultiModsItem.getInnerIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modificationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.MultiModsItem.getInnerPairType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modificationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.MultiModsItem.getKpi

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.MultiModsItem.getModificationByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modificationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.MultiModsItem.getPurchasedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.modifications.MultiModsItem.getPurchasedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.modifications.MultiModsItem.getPurchasedModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.modifications.MultiModsItem.getServerAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.MultiModsItem.isMultiAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.MultiModsItem.isPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.modifications.MultiModsItem.mayDiscardInner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.MultiModsItem.mayPurchaseInner

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.modifications.MultiModsItem.mayPurchaseInnerWithExchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.modifications.MultiModsItem.modifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PAIR_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FIRST", 
    "NOT_SET", 
    "SECOND"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_descriptor", 
    "_getDefaultPrice", 
    "_getDefaultState", 
    "_getDefaultTooltip", 
    "_getStateCheckResult", 
    "_parentStepID", 
    "_price", 
    "_state", 
    "_tooltip", 
    "actionID", 
    "actionType", 
    "getActiveID", 
    "getCategories", 
    "getImageName", 
    "getKpi", 
    "getLocName", 
    "getLocNameRes", 
    "getLocSplitNameRes", 
    "getPrice", 
    "getServerAction", 
    "getSlotCategory", 
    "getState", 
    "getTechName", 
    "getTooltip", 
    "isChangeable", 
    "isDisabled", 
    "isFeatureAction", 
    "isMultiAction", 
    "isPersistent", 
    "isSelectable", 
    "itemTypeID", 
    "itemTypeName", 
    "mayPurchase", 
    "mayPurchaseWithExchange", 
    "parentStepID"
  ], 
  "bases": [
    "gui.veh_post_progression.models.purchase.PurchaseProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem._getDefaultPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem._getDefaultState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem._getDefaultTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem._getStateCheckResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.actionID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.actionType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getActiveID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getCategories

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getImageName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getKpi

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getLocName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getLocNameRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getLocSplitNameRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getServerAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factory, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getSlotCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.isChangeable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.isFeatureAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.isMultiAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.isPersistent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.isSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.mayPurchaseWithExchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.parentStepID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CHANGEABLE", 
    "PERSISTENT", 
    "SELECTABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FEATURE", 
    "MULTIMOD", 
    "ROLESLOT", 
    "SIMPLEMOD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PostProgressionActionTooltip._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.PurchaseCheckResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.veh_post_progression.models.purchase.PurchaseCheckResult"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.modifications.PurchaseProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EXCHANGE_PROCESSORS", 
    "_PurchaseProvider__wallet", 
    "isEnoughMoney", 
    "mayConsume", 
    "mayConsumeWithExhange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.modifications.PurchaseProvider.isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, balance, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PurchaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.modifications.PurchaseProvider.mayConsume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, balance, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PurchaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.modifications.PurchaseProvider.mayConsumeWithExhange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, balance, price, creditsRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.PurchaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.modifications.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.ROLESLOT_FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

roleSlot

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.RoleSlotModItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_RoleSlotModItem__applyDynamicSlotCategory", 
    "_RoleSlotModItem__itemsCache", 
    "_RoleSlotModItem__slotCategory", 
    "_getDefaultPrice", 
    "_getDefaultState", 
    "_getDefaultTooltip", 
    "getServerAction", 
    "getSlotCategory"
  ], 
  "bases": [
    "gui.veh_post_progression.models.modifications.FeatureModItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.RoleSlotModItem._RoleSlotModItem__applyDynamicSlotCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.RoleSlotModItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.RoleSlotModItem._getDefaultPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.RoleSlotModItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.RoleSlotModItem._getDefaultState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.RoleSlotModItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.RoleSlotModItem._getDefaultTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.RoleSlotModItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.RoleSlotModItem.getServerAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factory, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.RoleSlotModItem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.RoleSlotModItem.getSlotCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.RoleSlotModItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.SimpleModItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SimpleModItem__applyExternalPrice", 
    "_getDefaultPrice", 
    "_getDefaultState", 
    "_getDefaultTooltip", 
    "getKpi"
  ], 
  "bases": [
    "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.SimpleModItem._SimpleModItem__applyExternalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, externalPrice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.SimpleModItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.SimpleModItem._getDefaultPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.SimpleModItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.SimpleModItem._getDefaultState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.SimpleModItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.SimpleModItem._getDefaultTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.SimpleModItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.SimpleModItem.getKpi

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications.SimpleModItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.SlotCategories

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.VALID_CHECK_RESULT

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.purchase.PurchaseCheckResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications._ACTION_RES_STUB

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications._ActionByNameFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_nameToType", 
    "construct"
  ], 
  "bases": [
    "gui.veh_post_progression.models.modifications._ActionByTypeFactory"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications._ActionByNameFactory.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentStepID, descriptor, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications._ActionByNameFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications._ActionByTypeFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_construct", 
    "_producedType", 
    "construct"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications._ActionByTypeFactory._construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, producedType, parentStepID, descriptor, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications._ActionByTypeFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications._ActionByTypeFactory.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentStepID, descriptor, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.modifications._ActionByTypeFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications._NOT_PURCHASED_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.modifications.collectKpi

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.getActionModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parentStepID, stepActionInfo, progression)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.getPostProgressionPrice

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.modifications.unique

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumeration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- gui.veh_post_progression.models.modifications - **EXPOSES_RUNTIME_INSTANCE** -> gui.veh_post_progression.models.purchase.PurchaseCheckResult (Instance found in module global namespace)
- gui.veh_post_progression.models.modifications._ActionByNameFactory - **INHERITS** -> gui.veh_post_progression.models.modifications._ActionByTypeFactory (Runtime class __bases__)
- gui.veh_post_progression.models.modifications._ActionByNameFactory - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications._ActionByNameFactory.construct (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **INHERITS** -> gui.veh_post_progression.models.purchase.PurchaseProvider (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.itemTypeName (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.getSlotCategory (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.parentStepID (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.getCategories (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem._getDefaultTooltip (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.isSelectable (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.actionID (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.getServerAction (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.isChangeable (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.isDisabled (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.isFeatureAction (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.getActiveID (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.getPrice (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.getKpi (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.isPersistent (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.itemTypeID (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.getLocSplitNameRes (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem._getDefaultState (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.isMultiAction (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.getLocName (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.getState (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem._getStateCheckResult (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.getTechName (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.mayPurchase (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.getTooltip (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem._getDefaultPrice (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.actionType (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.getLocNameRes (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.getImageName (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.SimpleModItem - **INHERITS** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.SimpleModItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.SimpleModItem.getKpi (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.SimpleModItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.SimpleModItem._getDefaultTooltip (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.SimpleModItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.SimpleModItem._getDefaultPrice (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.SimpleModItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.SimpleModItem._SimpleModItem__applyExternalPrice (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.SimpleModItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.SimpleModItem._getDefaultState (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.SlotCategories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.MultiModsItem - **INHERITS** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem.getKpi (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem._getDefaultTooltip (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem.getInnerPairType (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem._MultiModsItem__getModificationByID (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem.mayPurchaseInner (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem.isPurchased (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem.getInnerIdx (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem._getDefaultState (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem.isMultiAction (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem.mayDiscardInner (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem._MultiModsItem__fillModifications (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem.getServerAction (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem.getPurchasedID (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem.getPurchasedModification (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.MultiModsItem.modifications (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem.getModificationByID (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem.getPurchasedIdx (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem._getDefaultPrice (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem.getActiveID (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem._MultiModsItem__getStateCheckResult (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.MultiModsItem.mayPurchaseInnerWithExchange (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.IItemsCache - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.IItemsCache.waitForSync (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.IItemsCache - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.IItemsCache.items (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.IItemsCache - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.IItemsCache - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.IItemsCache.update (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.IItemsCache - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.IItemsCache.fini (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.IItemsCache - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.IItemsCache.init (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.IItemsCache - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionTooltip - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.PostProgressionActionTooltip - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionTooltip._member_type_ (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.Enum - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.Enum._member_type_ (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.Enum - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.Enum._convert (Runtime class dictionary)
- gui.veh_post_progression.models.modifications - **EXPOSES_RUNTIME_INSTANCE** -> gui.veh_post_progression.models.ext_money.ExtendedMoney (Instance found in module global namespace)
- gui.veh_post_progression.models.modifications.PurchaseProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.PurchaseProvider - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PurchaseProvider.mayConsumeWithExhange (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PurchaseProvider - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PurchaseProvider.mayConsume (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PurchaseProvider - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PurchaseProvider.isEnoughMoney (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.KPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.KPI - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.KPI.name (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.KPI - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.KPI.vehicleTypes (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.KPI - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.KPI.type (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.KPI - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.KPI - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.KPI.value (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.KPI - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.KPI.specValue (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.KPI - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.KPI.isDebuff (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.KPI - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.KPI.isPositive (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.KPI - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.KPI.situational (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.KPI - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.KPI.getDescriptionR (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.KPI - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.KPI.Type (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.KPI - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.KPI.Name (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.PostProgressionActionState - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.PostProgressionActionState._member_type_ (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PurchaseCheckResult - **INHERITS** -> gui.veh_post_progression.models.purchase.PurchaseCheckResult (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.veh_post_progression.models.modifications - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.veh_post_progression.models.modifications.ExtendedMoney - **INHERITS** -> gui.shared.money.Money (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.ExtendedMoney - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.ExtendedMoney - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.modifications.ExtendedMoney.xp (Runtime property descriptor)
- gui.veh_post_progression.models.modifications - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.veh_post_progression.models.modifications.ExtendedGuiItemEconomyCode - **INHERITS** -> gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.FeatureModItem - **INHERITS** -> gui.veh_post_progression.models.modifications.PostProgressionActionItem (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.FeatureModItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.FeatureModItem._getDefaultTooltip (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.FeatureModItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.FeatureModItem.isDisabled (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.FeatureModItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.FeatureModItem.isFeatureAction (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.FeatureModItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.FeatureModItem._getDefaultState (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.FeatureModItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.FeatureModItem._getDefaultPrice (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.FeatureModItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.FeatureModItem.getActiveID (Runtime class dictionary)
- gui.veh_post_progression.models.modifications - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.veh_post_progression.models.modifications.RoleSlotModItem - **INHERITS** -> gui.veh_post_progression.models.modifications.FeatureModItem (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.RoleSlotModItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.RoleSlotModItem._getDefaultTooltip (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.RoleSlotModItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.RoleSlotModItem.getSlotCategory (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.RoleSlotModItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.RoleSlotModItem._getDefaultPrice (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.RoleSlotModItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.RoleSlotModItem._getDefaultState (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.RoleSlotModItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.RoleSlotModItem._RoleSlotModItem__applyDynamicSlotCategory (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.RoleSlotModItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications.RoleSlotModItem.getServerAction (Runtime class dictionary)
- gui.veh_post_progression.models.modifications - **EXPOSES_RUNTIME_INSTANCE** -> gui.veh_post_progression.models.ext_money.ExtendedMoney (Instance found in module global namespace)
- gui.veh_post_progression.models.modifications._ActionByTypeFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.modifications._ActionByTypeFactory - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications._ActionByTypeFactory._construct (Runtime class dictionary)
- gui.veh_post_progression.models.modifications._ActionByTypeFactory - **DECLARES_METHOD** -> gui.veh_post_progression.models.modifications._ActionByTypeFactory.construct (Runtime class dictionary)