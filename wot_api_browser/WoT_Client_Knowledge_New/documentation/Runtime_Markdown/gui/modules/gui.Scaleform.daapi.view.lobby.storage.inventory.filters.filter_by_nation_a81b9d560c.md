# gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation
- **Objects:** 51
- **Updated:** 2026-12-02 11:02:02

## Objects

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_nation.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FiltrableInventoryCategoryByNationTabView", 
    "GUI_NATIONS", 
    "ItemsWithTypeAndNationFilterTabViewMeta", 
    "R", 
    "REQ_CRITERIA", 
    "absolute_import", 
    "backport", 
    "nations"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getFilteredCriteria", 
    "_initFilter", 
    "_parseLoadedFilters", 
    "_prepareDataForFilterSaving", 
    "_shouldShowCounter", 
    "resetFilter", 
    "selectNation"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ItemsWithTypeAndNationFilterTabViewMeta.ItemsWithTypeAndNationFilterTabViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._getFilteredCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._initFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._parseLoadedFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._prepareDataForFilterSaving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._shouldShowCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView.resetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView.selectNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_initNationFilterS", 
    "selectNation"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta.as_initNationFilterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta.selectNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta.as_initNationFilterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta.selectNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView - **INHERITS** -> gui.Scaleform.daapi.view.meta.ItemsWithTypeAndNationFilterTabViewMeta.ItemsWithTypeAndNationFilterTabViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._shouldShowCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._parseLoadedFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._getFilteredCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._initFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._prepareDataForFilterSaving (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView.selectNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView.resetFilter (Runtime class dictionary)