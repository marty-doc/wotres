# gui.Scaleform.daapi.view.lobby.customization.context.customization_mode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.context.customization_mode
- **Objects:** 244
- **Updated:** 2026-12-02 11:01:10

## Objects

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 60, 
  "attribute_names": [
    "AnimationSequence", 
    "Area", 
    "C11N_ITEM_TYPE_MAP", 
    "C11nId", 
    "COMMON_C11N_AUTO_INSTALL_TYPES", 
    "CustomizationMode", 
    "CustomizationModeSource", 
    "CustomizationSlotUpdateVO", 
    "CustomizationTabs", 
    "CustomizationType", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IHangarSpace", 
    "IItemsCache", 
    "ISoundEventChecker", 
    "ITEM_TYPE_TO_SLOT_TYPE", 
    "Math", 
    "OutfitInfo", 
    "R", 
    "SLOT_DEFAULT_ALLOWED_MODEL", 
    "SYSTEM_MESSAGES", 
    "SeasonType", 
    "SystemMessages", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "copy", 
    "customizationSlotIdToUid", 
    "dependency", 
    "emptyComponent", 
    "first", 
    "fitOutfit", 
    "g_currentVehicle", 
    "getAttachmentHangingEffect", 
    "getAvailableSlots", 
    "getComponentFromSlot", 
    "getCurrentVehicleAvailableRegionsMap", 
    "getItemAppliedCount", 
    "getItemFromSlot", 
    "getItemInventoryCount", 
    "getPurchaseLimit", 
    "getSlotDataFromSlot", 
    "isItemLimitReached", 
    "isItemsQuantityLimitReached", 
    "isSlotFilled", 
    "logging", 
    "math_utils", 
    "partial", 
    "removeItemsFromOutfit", 
    "typing", 
    "viewitems", 
    "wrappedProcess"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.Area

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "MISC", 
    "TANK_PARTS"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartIndexes"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

C11nId(areaId, slotType, regionIdx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "areaId", 
    "regionIdx", 
    "slotType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new C11nId object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new C11nId object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId.areaId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId.regionIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId.slotType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 91, 
  "attribute_names": [
    "_applyItems", 
    "_cancelChanges", 
    "_configureAttachmentComponent", 
    "_events", 
    "_fillOutfits", 
    "_fitOutfits", 
    "_getAnchorVOs", 
    "_getAppliedItems", 
    "_getCommonComponent", 
    "_getOutfitForSlot", 
    "_getRequestData", 
    "_hangarSpace", 
    "_installCommonItem", 
    "_installItem", 
    "_isOutfitsEmpty", 
    "_isOutfitsModified", 
    "_itemsCache", 
    "_onSpaceDestroy", 
    "_onStart", 
    "_onStop", 
    "_onVehicleChangeStarted", 
    "_playInstallEffect", 
    "_removeCommonItem", 
    "_removeHiddenFromOutfit", 
    "_removeItem", 
    "_selectCommonItem", 
    "_selectItem", 
    "_selectSlot", 
    "_sellItem", 
    "_service", 
    "_soundEventChecker", 
    "_unselectItem", 
    "_unselectSlot", 
    "_validateItem", 
    "applyItems", 
    "cancelChanges", 
    "changeAttachmentScale", 
    "changeTab", 
    "currentOutfit", 
    "fini", 
    "getAnchorParams", 
    "getAnchorVOs", 
    "getAppliedItems", 
    "getComponentFromSlot", 
    "getDependenciesData", 
    "getItemAppliedCount", 
    "getItemFromSlot", 
    "getItemInventoryCount", 
    "getModifiedOutfit", 
    "getModifiedOutfits", 
    "getOriginalOutfit", 
    "getOriginalOutfits", 
    "getOutfitsInfo", 
    "getOutfitsLockedItemsCount", 
    "getPurchaseLimit", 
    "getSlotDataFromSlot", 
    "installItem", 
    "isInited", 
    "isOutfitsEmpty", 
    "isOutfitsHasLockedItems", 
    "isOutfitsModified", 
    "isRegion", 
    "onVehicleChangeStarted", 
    "originalOutfits", 
    "outfits", 
    "prevTabId", 
    "removeFromSlots", 
    "removeItem", 
    "removeItemsFromSeason", 
    "returnToPreviousTab", 
    "rotateAttachment", 
    "season", 
    "selectItem", 
    "selectSlot", 
    "selectedItem", 
    "selectedSlot", 
    "sellItem", 
    "slotType", 
    "source", 
    "start", 
    "stop", 
    "tabId", 
    "tabs", 
    "unselectItem", 
    "unselectSlot", 
    "updateOutfits"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._cancelChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._configureAttachmentComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, item, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._fillOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._fitOutfits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._getAnchorVOs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._getAppliedItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._getCommonComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._getOutfitForSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._getRequestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, purchaseItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._installCommonItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._installItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._isOutfitsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._isOutfitsModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._onSpaceDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._onStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._onStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._playInstallEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._removeCommonItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._removeHiddenFromOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._removeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._selectCommonItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, progressionLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._selectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, progressionLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._selectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._unselectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._unselectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._validateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.cancelChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.changeAttachmentScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, scaleFactorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.changeTab

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.currentOutfit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getAnchorVOs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getAppliedItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getComponentFromSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getDependenciesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getItemAppliedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getItemFromSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getItemInventoryCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getModifiedOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getModifiedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getOriginalOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getOriginalOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getOutfitsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getOutfitsLockedItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getPurchaseLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getSlotDataFromSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.installItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.isOutfitsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.isOutfitsHasLockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.isOutfitsModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.isRegion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.originalOutfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.prevTabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.removeFromSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.removeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.removeItemsFromSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.returnToPreviousTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.rotateAttachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.season

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.selectItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.selectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.selectedItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.selectedSlot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.slotType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.source

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.tabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.unselectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.unselectSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.updateOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationModeSource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BOTTOM_PANEL", 
    "CAROUSEL", 
    "CONTEXT_MENU", 
    "NOTIFICATION", 
    "PROPERTIES_SHEET", 
    "REWARD_WINDOW", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CustomizationSlotUpdateVO(slotId, itemIntCD, uid)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "itemIntCD", 
    "slotId", 
    "uid"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationSlotUpdateVO object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationSlotUpdateVO object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO.itemIntCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO.slotId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO.uid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ALL", 
    "ALWAYS_ENABLED", 
    "ATTACHMENTS", 
    "CAMOUFLAGES", 
    "DEFAULT", 
    "EMBLEMS", 
    "INSCRIPTIONS", 
    "ITEM_TYPES", 
    "MODES", 
    "MODIFICATIONS", 
    "PAINTS", 
    "PROJECTION_DECALS", 
    "REGIONS", 
    "SLOT_TYPES", 
    "STAT_TRACKERS", 
    "STYLES", 
    "STYLES_2D", 
    "STYLES_3D", 
    "TABS_WITH_RARITY", 
    "TAB_NAMES", 
    "TAB_TO_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Entities and Components, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Camera and View, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ISoundEventChecker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "lockPlayingSounds", 
    "unlockPlayingSounds"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ISoundEventChecker.lockPlayingSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ISoundEventChecker"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ISoundEventChecker.unlockPlayingSounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ISoundEventChecker"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

OutfitInfo(original, modified)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "modified", 
    "original"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new OutfitInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new OutfitInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo.modified

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo.original

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.R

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

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SLOT_DEFAULT_ALLOWED_MODEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

default

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_EQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_EQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_AND_REEQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_REEQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_REEQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_SPACE", 
    "BUY_AND_REEQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_REEQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_REEQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_FREE_VEHICLE_LIMIT_ERROR", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_CREDITS", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_GOLD", 
    "BUY_TANKMEN_BERTHS_SERVER_ERROR", 
    "BUY_TANKMEN_BERTHS_SUCCESS", 
    "BUY_TANKMEN_BERTHS_WALLET_NOT_AVAILABLE", 
    "BUY_VEHICLE_SLOT_ERROR", 
    "BUY_VEHICLE_SLOT_ERROR2", 
    "CHALLENGES_ACTIVATE_SERVERERROR", 
    "CHALLENGES_ACTIVATE_SUCCESS_TEXT", 
    "CHALLENGES_ACTIVATE_SUCCESS_TITLE", 
    "CHALLENGES_CHALLENGEEND_BUTTON", 
    "CHALLENGES_CHALLENGEEND_TEXT", 
    "CHALLENGES_CHALLENGEEND_TITLE", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_HEADER", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_TEXT", 
    "CHALLENGES_FORMATTER_SPENT_CREDITS", 
    "CHALLENGES_FORMATTER_SPENT_CRYSTAL", 
    "CHALLENGES_FORMATTER_SPENT_GOLD", 
    "CHALLENGES_RESTART_FREE_TEXT", 
    "CHALLENGES_RESTART_FREE_TITLE", 
    "CHALLENGES_RESTART_PAID_TITLE", 
    "CHALLENGES_RESTART_SERVERERROR", 
    "CHALLENGES_SERVERERROR_COOLDOWN", 
    "CHALLENGES_SURRENDER_SERVERERROR", 
    "CHALLENGES_SURRENDER_SUCCESS_TEXT", 
    "CHANGE_TANKMAN_ROLE_FORBIDDEN", 
    "CHANGE_TANKMAN_ROLE_INVALID_ROLE", 
    "CHANGE_TANKMAN_ROLE_INVALID_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_CREDITS", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_GOLD", 
    "CHANGE_TANKMAN_ROLE_NO_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_SERVER_ERROR", 
    "CHANGE_TANKMAN_ROLE_SLOT_IS_TAKEN", 
    "CHANGE_TANKMAN_ROLE_WALLET_NOT_AVAILABLE", 
    "CHARGE_CREDITS_ERROR", 
    "CHARGE_CREDITS_ERROR_CREDITS", 
    "CHARGE_CREDITS_ERROR_GOLD", 
    "CHARGE_INVENTORY_ERROR", 
    "CHARGE_MONEY_SPENT", 
    "CHARGE_SERVER_ERROR", 
    "CHARGE_SERVER_ERROR_SAVE", 
    "CHARGE_SUCCESS", 
    "CHARGE_SUCCESS_SAVE", 
    "CHECKOUT_ERROR", 
    "CLANS_ISCLANPROFILEDISABLED", 
    "CLANS_NOTIFICATIONS_ACCEPT", 
    "CLANS_NOTIFICATIONS_ALREADYINVITESENT", 
    "CLANS_NOTIFICATIONS_DECLINE", 
    "CLANS_NOTIFICATIONS_FROM", 
    "CLANS_NOTIFICATIONS_INFO", 
    "CLANS_NOTIFICATIONS_INVITE", 
    "CLANS_NOTIFICATIONS_INVITEACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITEDECLINED", 
    "CLANS_NOTIFICATIONS_INVITES", 
    "CLANS_NOTIFICATIONS_INVITESENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESENT", 
    "CLANS_NOTIFICATIONS_INVITESSENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESSENT", 
    "CLANS_NOTIFICATIONS_INVITES_TURNOFF", 
    "CLANS_NOTIFICATIONS_INVITES_WATCHINVITES", 
    "CLANS_NOTIFICATIONS_INVITE_ACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITE_DECLINED", 
    "CLANS_NOTIFICATIONS_INVITE_EXPIRED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPACCEPTED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPDECLINED", 
    "CLANS_NOTIFICATIONS_REQUEST", 
    "CLANS_NOTIFICATIONS_REQUESTS", 
    "CLANS_NOTIFICATIONS_REQUESTSENT", 
    "CLANS_NOTIFICATIONS_REQUESTS_WATCHREQUESTS", 
    "CLANS_NOTIFICATIONS_REQUEST_ACCEPTED", 
    "CLANS_NOTIFICATIONS_REQUEST_DECLINED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_ALREADY_INVITED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_COOLDOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_UNKNOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_BANNED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_IN_CLAN_ALREADY", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_NOT_IN_CLAN", 
    "CLANS_REQUEST_ERRORS_APPLICATION_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_APPLICATION_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_BAD_REQUEST", 
    "CLANS_REQUEST_ERRORS_CANT_SEND_INVITES", 
    "CLANS_REQUEST_ERRORS_CLAN_CONSCRIPTION_CLOSED", 
    "CLANS_REQUEST_ERRORS_CLAN_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_CLAN_HAS_NOT_FREE_SPACE", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_DISBANDED", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_FULL", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_DEFAULT", 
    "CLANS_REQUEST_ERRORS_EXPORTER_ERROR_WAS_OCCURRED", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN_ACCOUNT_TYPE", 
    "CLANS_REQUEST_ERRORS_GLOBAL_MAP_ERROR_WAS_OCCURRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SeasonType"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.customizationSlotIdToUid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.emptyComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.fitOutfit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, availableRegionsMap)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.getAttachmentHangingEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (applyType, rarity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.getAvailableSlots

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.getComponentFromSlot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, slotId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.getCurrentVehicleAvailableRegionsMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.getItemAppliedCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, outfits)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.getItemFromSlot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.getItemInventoryCount

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.getPurchaseLimit

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.getSlotDataFromSlot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, slotId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.isItemLimitReached

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.isItemsQuantityLimitReached

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.isSlotFilled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, slotId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.removeItemsFromOutfit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.wrappedProcess

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_adisp_process__hideWaiting", 
    "_adisp_process__nextWaiting", 
    "_adisp_process__stepCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.wrappedProcess._adisp_process__hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.wrappedProcess"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.wrappedProcess._adisp_process__nextWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.wrappedProcess"
}

### gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.wrappedProcess._adisp_process__stepCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.wrappedProcess"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.isInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getAppliedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.prevTabId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getItemAppliedCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getOutfitsLockedItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._onStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._onStop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._playInstallEffect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.removeItemsFromSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.source (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._getRequestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getModifiedOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._onSpaceDestroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._getAppliedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._selectCommonItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getAnchorVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getSlotDataFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._getOutfitForSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._getAnchorVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.unselectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.isRegion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.changeTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._getCommonComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getOriginalOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.selectedSlot (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.tabs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.originalOutfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._fitOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._fillOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._unselectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getComponentFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._validateItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getPurchaseLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._removeHiddenFromOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.removeFromSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.changeAttachmentScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getItemInventoryCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.tabId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getOutfitsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.isOutfitsHasLockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.unselectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getDependenciesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._events (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getModifiedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._removeCommonItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.currentOutfit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._unselectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.selectedItem (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._installCommonItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getOriginalOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.season (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode._configureAttachmentComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.updateOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.getItemFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.returnToPreviousTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode.rotateAttachment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.Area - **INHERITS** -> vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo.modified (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo.original (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.OutfitInfo._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId.areaId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.C11nId.regionIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SeasonType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.wrappedProcess - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.wrappedProcess - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.wrappedProcess._adisp_process__hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.wrappedProcess - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.wrappedProcess._adisp_process__stepCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.wrappedProcess - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.wrappedProcess._adisp_process__nextWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ISoundEventChecker - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ISoundEventChecker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ISoundEventChecker.lockPlayingSounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ISoundEventChecker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ISoundEventChecker.unlockPlayingSounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO.slotId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO.itemIntCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationSlotUpdateVO.uid (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode - **IMPORTS** -> math_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationModeSource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.IItemsCache.onDisconnected (Runtime class dictionary)