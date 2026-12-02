# gui.Scaleform.daapi.view.lobby.customization.context.custom_mode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.context.custom_mode
- **Objects:** 174
- **Updated:** 2026-12-02 11:01:10

## Objects

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "Area", 
    "BigWorld", 
    "C11nId", 
    "CamouflageComponent", 
    "CustomMode", 
    "CustomizationMode", 
    "CustomizationsSeller", 
    "DEFAULT_PALETTE", 
    "EMPTY_PERSONAL_NUMBER", 
    "GUI_ITEM_TYPE", 
    "Options", 
    "OutfitApplier", 
    "PersonalNumberComponent", 
    "ProjectionDecalComponent", 
    "SeasonType", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "emptyComponent", 
    "fitPersonalNumber", 
    "formatPersonalNumber", 
    "g_currentVehicle", 
    "getAvailableRegions", 
    "getCustomPurchaseItems", 
    "getOutfitWithoutItems", 
    "isItemsQuantityLimitReached", 
    "isNeedToMirrorProjectionDecal", 
    "isPersonalNumberAllowed", 
    "isSlotFilled", 
    "logging", 
    "typing", 
    "wrappedProcess"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.Area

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new C11nId object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new C11nId object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId.areaId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId.regionIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId.slotType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CamouflageComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "appliedTo", 
    "customType", 
    "fields", 
    "id", 
    "palette", 
    "patternSize", 
    "toDict"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CamouflageComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CamouflageComponent"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_CustomMode__SELFINSTALL_ITEM_TYPES", 
    "_CustomMode__configureCamouflageComponent", 
    "_CustomMode__configurePersonalNumberComponent", 
    "_CustomMode__configureProjectionDecalComponent", 
    "_CustomMode__configureProjectionDecalComponentMirror", 
    "_CustomMode__configureProjectionDecalComponentProgression", 
    "_CustomMode__configureProjectionDecalComponentScale", 
    "_CustomMode__getBaseComponent", 
    "_applyItems", 
    "_fillOutfits", 
    "_getComponent", 
    "_getRequestData", 
    "_installItem", 
    "_isOutfitsEmpty", 
    "_isOutfitsModified", 
    "_removeItem", 
    "_selectItem", 
    "_selectSlot", 
    "_sellItem", 
    "_unselectItem", 
    "_unselectSlot", 
    "changeCamouflageColor", 
    "changeCamouflageScale", 
    "changeItemProgression", 
    "changeProjectionDecalScale", 
    "enableEditMode", 
    "getNotModifiedItems", 
    "getPurchaseItems", 
    "installItemToAllSeasons", 
    "installItemToAllTankAreas", 
    "isPossibleToInstallItemForAllSeasons", 
    "isPossibleToInstallToAllTankAreas", 
    "mirrorDecal", 
    "previewItem", 
    "removeItemFromAllSeasons", 
    "removeItemFromAllTankAreas", 
    "removeItemPreview", 
    "removeItems", 
    "storedProgressionLevel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureCamouflageComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configurePersonalNumberComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureProjectionDecalComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, item, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureProjectionDecalComponentMirror

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, item, prevItem, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureProjectionDecalComponentProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, item, prevItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureProjectionDecalComponentScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__getBaseComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._fillOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._getRequestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, purchaseItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._installItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._isOutfitsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._isOutfitsModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._removeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._selectItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._selectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._unselectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._unselectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.changeCamouflageColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, paletteIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.changeCamouflageScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.changeItemProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.changeProjectionDecalScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.enableEditMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.getNotModifiedItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.getPurchaseItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.installItemToAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, slotData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.installItemToAllTankAreas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, slotType, slotData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.isPossibleToInstallItemForAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.isPossibleToInstallToAllTankAreas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.mirrorDecal

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.previewItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.removeItemFromAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.removeItemFromAllTankAreas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.removeItemPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.removeItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onlyCurrent, *intCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.storedProgressionLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._cancelChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._configureAttachmentComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, item, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._fillOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._fitOutfits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getAnchorVOs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getAppliedItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getCommonComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getOutfitForSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getRequestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, purchaseItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._installCommonItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._installItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._isOutfitsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._isOutfitsModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._onSpaceDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._onStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._onStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._playInstallEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._removeCommonItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._removeHiddenFromOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._removeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._selectCommonItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, progressionLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._selectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, progressionLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._selectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._unselectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._unselectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._validateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.cancelChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.changeAttachmentScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, scaleFactorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.changeTab

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.currentOutfit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getAnchorVOs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getAppliedItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getComponentFromSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getDependenciesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getItemAppliedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getItemFromSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getItemInventoryCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getModifiedOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getModifiedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getOriginalOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getOriginalOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getOutfitsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getOutfitsLockedItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getPurchaseLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getSlotDataFromSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.installItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isOutfitsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isOutfitsHasLockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isOutfitsModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isRegion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.originalOutfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.prevTabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.removeFromSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.removeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.removeItemsFromSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.returnToPreviousTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.rotateAttachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.season

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.selectItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.selectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.selectedItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.selectedSlot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.slotType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.source

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.tabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.unselectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.unselectSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.updateOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._getTotalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.DEFAULT_PALETTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.EMPTY_PERSONAL_NUMBER

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.Options

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "COMBO_MIRRORED", 
    "MIRRORED_HORIZONTALLY", 
    "MIRRORED_VERTICALLY", 
    "NONE", 
    "PROJECTION_DECALS_ALLOWED_OPTIONS", 
    "PROJECTION_DECALS_ALLOWED_OPTIONS_VALUE", 
    "RANGE"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "appliedTo", 
    "customType", 
    "fields", 
    "id", 
    "isFilled", 
    "number", 
    "toDict"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "customType", 
    "doubleSided", 
    "fields", 
    "id", 
    "isFilled", 
    "isMirroredHorizontally", 
    "isMirroredVertically", 
    "matchingTag", 
    "options", 
    "position", 
    "preview", 
    "progressionLevel", 
    "rotation", 
    "scale", 
    "scaleFactorId", 
    "showOn", 
    "slotId", 
    "tags", 
    "tintColor"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent.isMirroredHorizontally

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent.isMirroredVertically

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent.matchingTag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.SeasonType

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.SeasonType"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode._logger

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.emptyComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.fitPersonalNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number, digitsCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.formatPersonalNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number, digitsCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.getAvailableRegions

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.getCustomPurchaseItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.getOutfitWithoutItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfitsInfo, intCD, count)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.isItemsQuantityLimitReached

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.isNeedToMirrorProjectionDecal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, slot)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.isPersonalNumberAllowed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personalNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.isSlotFilled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, slotId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess._adisp_process__hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess._adisp_process__nextWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess._adisp_process__stepCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CamouflageComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CamouflageComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CamouflageComponent.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__getBaseComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._getComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureProjectionDecalComponentProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureProjectionDecalComponentScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._getRequestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.storedProgressionLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureCamouflageComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.installItemToAllTankAreas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.removeItemPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.removeItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureProjectionDecalComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.changeItemProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.previewItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._unselectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._unselectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.changeCamouflageScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureProjectionDecalComponentMirror (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.changeCamouflageColor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.enableEditMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.removeItemFromAllSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._fillOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.installItemToAllSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.removeItemFromAllTankAreas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.changeProjectionDecalScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.getNotModifiedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configurePersonalNumberComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.getPurchaseItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.isPossibleToInstallItemForAllSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.isPossibleToInstallToAllTankAreas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.mirrorDecal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId.areaId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId.regionIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent.isFilled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.SeasonType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess._adisp_process__hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess._adisp_process__stepCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess._adisp_process__nextWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._getTotalPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._getMsgCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getAppliedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.prevTabId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getItemAppliedCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getOutfitsLockedItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._onStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._onStop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._playInstallEffect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.removeItemsFromSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.source (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getRequestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getModifiedOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._onSpaceDestroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getAppliedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._selectCommonItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getAnchorVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getSlotDataFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getOutfitForSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getAnchorVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.unselectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isRegion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.changeTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getCommonComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getOriginalOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.selectedSlot (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.tabs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.originalOutfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._fitOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._fillOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._unselectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getComponentFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._validateItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getPurchaseLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._removeHiddenFromOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.removeFromSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.changeAttachmentScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getItemInventoryCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.tabId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getOutfitsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isOutfitsHasLockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.unselectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getDependenciesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._events (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getModifiedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._removeCommonItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.currentOutfit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._unselectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.selectedItem (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._installCommonItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getOriginalOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.season (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._configureAttachmentComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.updateOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getItemFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.returnToPreviousTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.rotateAttachment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent.matchingTag (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent.isFilled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent.isMirroredVertically (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent.isMirroredHorizontally (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.Area - **INHERITS** -> vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode - **IMPORTS** -> BigWorld (Runtime module namespace reference)