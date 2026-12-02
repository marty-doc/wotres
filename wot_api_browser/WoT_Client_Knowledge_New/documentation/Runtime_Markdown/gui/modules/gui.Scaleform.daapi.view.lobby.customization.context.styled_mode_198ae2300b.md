# gui.Scaleform.daapi.view.lobby.customization.context.styled_mode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.context.styled_mode
- **Objects:** 244
- **Updated:** 2026-12-02 11:01:11

## Objects

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "Area", 
    "C11nId", 
    "CLIENT_COMMAND_SOURCES", 
    "CustomizationMode", 
    "CustomizationOutfit", 
    "CustomizationSlotUpdateVO", 
    "CustomizationsSeller", 
    "GUI_ITEM_TYPE", 
    "HINT_SHOWN_STATUS", 
    "ISettingsCore", 
    "OnceOnlyHints", 
    "Outfit", 
    "OutfitApplier", 
    "OutfitInfo", 
    "SeasonType", 
    "StyledMode", 
    "VehicleAutoStyleEquipProcessor", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "customizationSlotIdToUid", 
    "dependency", 
    "fitOutfit", 
    "g_currentVehicle", 
    "getCurrentVehicleAvailableRegionsMap", 
    "getEditableStyleOutfitDiff", 
    "getStyleProgressionOutfit", 
    "getStylePurchaseItems", 
    "getStyledModeRequestData", 
    "logging", 
    "parseCompDescr", 
    "removeItemFromEditableStyle", 
    "typing", 
    "wrappedProcess"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Area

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new C11nId object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new C11nId object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId.areaId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId.regionIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId.slotType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CLIENT_COMMAND_SOURCES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "RANGE", 
    "RENTED_STYLE_RADIAL_MENU", 
    "UNDEFINED"
  ], 
  "bases": []
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._cancelChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._configureAttachmentComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, item, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._fillOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._fitOutfits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getAnchorVOs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getAppliedItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getCommonComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getOutfitForSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getRequestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, purchaseItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._installCommonItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._installItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._isOutfitsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._isOutfitsModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._onSpaceDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._onStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._onStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._playInstallEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._removeCommonItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._removeHiddenFromOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._removeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._selectCommonItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, progressionLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._selectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, progressionLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._selectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._unselectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._unselectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._validateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.cancelChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.changeAttachmentScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, scaleFactorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.changeTab

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.currentOutfit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getAnchorVOs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getAppliedItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getComponentFromSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getDependenciesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getItemAppliedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getItemFromSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getItemInventoryCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getModifiedOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getModifiedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getOriginalOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getOriginalOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getOutfitsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getOutfitsLockedItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getPurchaseLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getSlotDataFromSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.installItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isOutfitsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isOutfitsHasLockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isOutfitsModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isRegion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.originalOutfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.prevTabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.removeFromSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.removeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.removeItemsFromSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.returnToPreviousTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.rotateAttachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.season

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.selectItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.selectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.selectedItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.selectedSlot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.slotType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.source

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.tabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.unselectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.unselectSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.updateOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "applyAreaBitmaskToDict", 
    "applyDiff", 
    "attachments", 
    "camouflages", 
    "countComponents", 
    "customType", 
    "decals", 
    "dismountComponents", 
    "dismountUnsuitableComponents", 
    "empty", 
    "fields", 
    "getDiff", 
    "getGunInsignias", 
    "getInvisibilityCamouflageId", 
    "insignias", 
    "makeCompDescr", 
    "modifications", 
    "paints", 
    "personal_numbers", 
    "projection_decals", 
    "removeComponent", 
    "removeComponents", 
    "sequences", 
    "serial_number", 
    "shrinkAreaBitmask", 
    "slotIdToDict", 
    "stat_trackers", 
    "styleId", 
    "styleProgressionLevel", 
    "wipe"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.applyAreaBitmaskToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.applyDiff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.countComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, typeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.dismountComponents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.dismountUnsuitableComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, oldVehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.empty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.getDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.getGunInsignias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.getInvisibilityCamouflageId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.makeCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.removeComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, typeId, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.removeComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.shrinkAreaBitmask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.slotIdToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.wipe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationSlotUpdateVO object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationSlotUpdateVO object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO.itemIntCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO.slotId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO.uid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_errorHandler", 
    "_getMsgCtx", 
    "_getTotalPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._getTotalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.GUI_ITEM_TYPE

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.HINT_SHOWN_STATUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OnceOnlyHints

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "_Outfit__getTypeRegions", 
    "_Outfit__itemsCounter", 
    "_Outfit__styleProgressionLevel", 
    "_Outfit__styleSerialNumber", 
    "_construct", 
    "_containers", 
    "_id", 
    "_originalCDT", 
    "_styleDescr", 
    "_validateVehicle", 
    "_vehicleCD", 
    "adjust", 
    "chassis", 
    "clear", 
    "containers", 
    "copy", 
    "customizationDisplayType", 
    "diff", 
    "discard", 
    "getContainer", 
    "gun", 
    "has", 
    "hull", 
    "id", 
    "invalidate", 
    "invalidateItemsCounter", 
    "isEmpty", 
    "isEqual", 
    "items", 
    "itemsCounter", 
    "itemsFull", 
    "misc", 
    "modelsSet", 
    "originalCustomizationDisplayType", 
    "pack", 
    "patch", 
    "progressionLevel", 
    "removePreview", 
    "removeStyle", 
    "serialNumber", 
    "setContainer", 
    "setProgressionLevel", 
    "setSerialNumber", 
    "slots", 
    "slotsData", 
    "style", 
    "turret", 
    "vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.HasStrCD"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit._Outfit__getTypeRegions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit._construct

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit._validateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.adjust

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.containers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.customizationDisplayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.diff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.has

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.hull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.invalidateItemsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.isEqual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.itemsCounter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.itemsFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.misc

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.modelsSet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.originalCustomizationDisplayType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.patch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.progressionLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.removePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.removeStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.serialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.setContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.setProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.setSerialNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.slots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.slotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.style

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.vehicleCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new OutfitInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new OutfitInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo.modified

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo.original

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.SeasonType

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.SeasonType"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "STYLE_SLOT", 
    "_applyItems", 
    "_cancelChanges", 
    "_fillOutfits", 
    "_getAnchorVOs", 
    "_getAppliedItems", 
    "_getRequestData", 
    "_installItem", 
    "_isOutfitsEmpty", 
    "_isOutfitsModified", 
    "_onStart", 
    "_onVehicleChangeStarted", 
    "_removeItem", 
    "_selectItem", 
    "_sellItem", 
    "_settingsCore", 
    "changeAutoRent", 
    "changeStyleProgressionLevel", 
    "clearStyle", 
    "getDependenciesData", 
    "getPurchaseItems", 
    "getStyleInfo", 
    "getStyleProgressionLevel", 
    "isAutoRentEnabled", 
    "modifiedStyle", 
    "originalStyle", 
    "prolongRent", 
    "removeStyle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._cancelChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._fillOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._getAnchorVOs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._getAppliedItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._getRequestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, purchaseItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._installItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._isOutfitsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._isOutfitsModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._onStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._removeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._selectItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.changeAutoRent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.changeStyleProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, toLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.clearStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.getDependenciesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.getPurchaseItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.getStyleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.getStyleProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.isAutoRentEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.modifiedStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.originalStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.prolongRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.removeStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.VehicleAutoStyleEquipProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode._logger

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.customizationSlotIdToUid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.fitOutfit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, availableRegionsMap)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.g_currentVehicle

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.getCurrentVehicleAvailableRegionsMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.getEditableStyleOutfitDiff

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, baseOutfit)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.getStyleProgressionOutfit

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.getStylePurchaseItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.getStyledModeRequestData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.parseCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customizationElementCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.removeItemFromEditableStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess._adisp_process__hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess._adisp_process__nextWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess._adisp_process__stepCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess"
}

**Additional Topics:** Vehicle Customization

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO.slotId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO.itemIntCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO.uid (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getAppliedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.prevTabId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getItemAppliedCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getOutfitsLockedItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._onStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._onStop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._playInstallEffect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.removeItemsFromSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.source (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getRequestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getModifiedOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._onSpaceDestroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getAppliedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._selectCommonItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getAnchorVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getSlotDataFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getOutfitForSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getAnchorVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.unselectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isRegion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.changeTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getCommonComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getOriginalOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.selectedSlot (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.tabs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.originalOutfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._fitOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._fillOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._unselectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getComponentFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._validateItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getPurchaseLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._removeHiddenFromOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.removeFromSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.changeAttachmentScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getItemInventoryCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.tabId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getOutfitsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isOutfitsHasLockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.unselectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getDependenciesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._events (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getModifiedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._removeCommonItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.currentOutfit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._unselectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.selectedItem (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._installCommonItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getOriginalOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.season (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._configureAttachmentComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.updateOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getItemFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.returnToPreviousTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.rotateAttachment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo.modified (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo.original (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId.areaId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId.regionIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OnceOnlyHints - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.SeasonType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._getTotalPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._getMsgCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **INHERITS** -> gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.setContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.setSerialNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.invalidateItemsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.misc (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.diff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.slots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.id (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.style (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit._validateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit._construct (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.isEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.removePreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.vehicleCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.has (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.containers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.customizationDisplayType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.itemsCounter (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.hull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.modelsSet (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.progressionLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.serialNumber (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.patch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.adjust (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.removeStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.setProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.slotsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.isEqual (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.discard (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.itemsFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.pack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.VehicleAutoStyleEquipProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess._adisp_process__hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess._adisp_process__stepCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess._adisp_process__nextWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.makeCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.removeComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.dismountUnsuitableComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.countComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.getGunInsignias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.shrinkAreaBitmask (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.removeComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.wipe (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.applyAreaBitmaskToDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.applyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.getInvisibilityCamouflageId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.slotIdToDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.dismountComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.empty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.getDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.getDependenciesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._fillOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.getStyleProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._getRequestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.changeStyleProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.originalStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._getAnchorVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._onStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.isAutoRentEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.getPurchaseItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._getAppliedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.getStyleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.changeAutoRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.clearStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.removeStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.modifiedStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.prolongRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Area - **INHERITS** -> vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)