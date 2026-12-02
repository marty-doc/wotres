# gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab
- **Objects:** 60
- **Updated:** 2026-12-02 11:02:01

## Objects

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/consumables_tab.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "ConsumablesTabView", 
    "FiltrableRegularCategoryByTypeTabView", 
    "GUI_ITEM_TYPE", 
    "R", 
    "REQ_CRITERIA", 
    "_ConsumableFilterBit", 
    "_TYPE_FILTER_ITEMS", 
    "_TYPE_ID_BIT_TO_TYPE_ID_MAP", 
    "absolute_import", 
    "getBuyEquipmentUrl", 
    "showShop", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getClientSectionKey", 
    "_getFilteredCriteria", 
    "_getItemTypeID", 
    "_getRequestCriteria", 
    "filterItems", 
    "navigateToStore"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableRegularCategoryByTypeTabView"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView._getClientSectionKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView._getFilteredCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView._getRequestCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invVehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView.navigateToStore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.FiltrableRegularCategoryByTypeTabView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getItemList", 
    "_lobbyContext"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.FiltrableRegularCategoryByTypeTabView._getItemList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.FiltrableRegularCategoryByTypeTabView"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.R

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

**Additional Topics:** User Interface, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA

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

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab._ConsumableFilterBit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "DEMOUNT_KITS", 
    "MENTORING_LICENSES", 
    "RECERTIFICATION_FORMS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.getBuyEquipmentUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab._ConsumableFilterBit - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.FiltrableRegularCategoryByTypeTabView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.FiltrableRegularCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.FiltrableRegularCategoryByTypeTabView._getItemList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableRegularCategoryByTypeTabView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView.navigateToStore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView._getFilteredCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView._getRequestCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.consumables_tab.ConsumablesTabView._getClientSectionKey (Runtime class dictionary)