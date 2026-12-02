# gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview
- **Objects:** 69
- **Updated:** 2026-12-02 11:02:34

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/showcase_style_buying_preview.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "IItemsCache", 
    "R", 
    "REQ_CRITERIA", 
    "VEHPREVIEW_CONSTANTS", 
    "VehicleShowcaseStyleBuyingPreview", 
    "VehicleStylePreview", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_currentPreviewVehicle", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.R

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VEHPREVIEW_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehicleShowcaseStyleBuyingPreview__getVehicleInfoDescVO", 
    "_VehicleShowcaseStyleBuyingPreview__itemsCache", 
    "_getAdditionalInfoVO", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_styleIsUnique", 
    "setBottomPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview._VehicleShowcaseStyleBuyingPreview__getVehicleInfoDescVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview._getAdditionalInfoVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview._styleIsUnique

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview.setBottomPanel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_VehicleStylePreview__handleWindowClose", 
    "_VehicleStylePreview__hangarSpace", 
    "_VehicleStylePreview__heroTanksControl", 
    "_VehicleStylePreview__onHangarCreateOrRefresh", 
    "_VehicleStylePreview__onVehicleLoading", 
    "_createSelectableLogic", 
    "_dispose", 
    "_getAdditionalInfoVO", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "closeView", 
    "onBackClick", 
    "setTopPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView", 
    "gui.Scaleform.daapi.view.meta.VehicleBasePreviewMeta.VehicleBasePreviewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview._VehicleStylePreview__handleWindowClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview._VehicleStylePreview__onHangarCreateOrRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview._VehicleStylePreview__onVehicleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctxEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview._createSelectableLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview._getAdditionalInfoVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview.onBackClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview.setTopPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview._styleIsUnique (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview._VehicleShowcaseStyleBuyingPreview__getVehicleInfoDescVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview.setBottomPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleShowcaseStyleBuyingPreview._getAdditionalInfoVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview - **INHERITS** -> gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleBasePreviewMeta.VehicleBasePreviewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview._createSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview._VehicleStylePreview__handleWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview._VehicleStylePreview__onVehicleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview.onBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview.setTopPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview._getAdditionalInfoVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VehicleStylePreview._VehicleStylePreview__onHangarCreateOrRefresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.showcase_style_buying_preview.VEHPREVIEW_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)