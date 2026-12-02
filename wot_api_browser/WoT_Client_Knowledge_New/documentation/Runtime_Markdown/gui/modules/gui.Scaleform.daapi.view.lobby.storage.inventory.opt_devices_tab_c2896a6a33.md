# gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab
- **Objects:** 88
- **Updated:** 2026-12-02 11:02:04

## Objects

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/opt_devices_tab.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "Currency", 
    "GUI_ITEM_TYPE", 
    "IN_GROUP_SORT_KEYS", 
    "IntEnum", 
    "ItemsActionsFactory", 
    "OptDevicesTabView", 
    "OrderedDict", 
    "R", 
    "REQ_CRITERIA", 
    "StorageDevicesTabViewMeta", 
    "TABS_SORT_ORDER", 
    "_BIT_TO_DEVICE_TYPE_MAP", 
    "_OptDeviceTypeFilter", 
    "_TYPE_FILTER_ITEMS", 
    "absolute_import", 
    "backport", 
    "g_playerEvents", 
    "getBuyOptionalDevicesUrl", 
    "showSellDialog", 
    "showShop"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.Currency"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.Currency"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.Currency"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.IntEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.IntEnum"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_OptDevicesTabView__onClientUpdate", 
    "_OptDevicesTabView__updateBalance", 
    "_buildItems", 
    "_dispose", 
    "_getClientSectionKey", 
    "_getFilteredCriteria", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "_getRequestCriteria", 
    "_getTypeFilters", 
    "_initFilter", 
    "_populate", 
    "navigateToStore", 
    "sellItem", 
    "upgradeItem"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StorageDevicesTabViewMeta.StorageDevicesTabViewMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._OptDevicesTabView__onClientUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._OptDevicesTabView__updateBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._buildItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._getClientSectionKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._getFilteredCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._getRequestCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invVehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._getTypeFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._initFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView.navigateToStore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView.sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView.upgradeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.R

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

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.StorageDevicesTabViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_initModulesFilterS", 
    "as_setBalanceValueS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.StorageDevicesTabViewMeta.as_initModulesFilterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.StorageDevicesTabViewMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.StorageDevicesTabViewMeta.as_setBalanceValueS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.StorageDevicesTabViewMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab._BIT_TO_DEVICE_TYPE_MAP

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OrderedDict__hardroot", 
      "type": "BWAutoImport._Link"
    }, 
    {
      "name": "_OrderedDict__root", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_OrderedDict__map", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "BWAutoImport.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab._OptDeviceTypeFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ALL", 
    "DELUXE", 
    "MODERNIZED", 
    "SIMPLE", 
    "TROPHY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab._OptDeviceTypeFilter._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab._OptDeviceTypeFilter"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.getBuyOptionalDevicesUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.showSellDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.StorageDevicesTabViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle.FiltrableInventoryCategoryByVehicleTabView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.StorageDevicesTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.StorageDevicesTabViewMeta.as_initModulesFilterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.StorageDevicesTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.StorageDevicesTabViewMeta.as_setBalanceValueS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.keys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.pop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.move_to_end (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.popitem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.iterkeys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.fromkeys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.setdefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.values (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OrderedDict.itervalues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.IntEnum - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.IntEnum._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab - **EXPOSES_RUNTIME_INSTANCE** -> BWAutoImport.OrderedDict (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab._OptDeviceTypeFilter - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab._OptDeviceTypeFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab._OptDeviceTypeFilter._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView - **INHERITS** -> gui.Scaleform.daapi.view.meta.StorageDevicesTabViewMeta.StorageDevicesTabViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._OptDevicesTabView__onClientUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._getClientSectionKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView.navigateToStore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._OptDevicesTabView__updateBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._buildItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._getFilteredCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._initFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._getTypeFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._getItemSortKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView.upgradeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.OptDevicesTabView._getRequestCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.opt_devices_tab.REQ_CRITERIA.BOOSTER (Runtime class dictionary)