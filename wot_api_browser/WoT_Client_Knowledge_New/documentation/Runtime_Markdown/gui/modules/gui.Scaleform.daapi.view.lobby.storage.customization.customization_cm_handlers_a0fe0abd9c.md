# gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers
- **Objects:** 99
- **Updated:** 2026-12-02 11:01:58

## Objects

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/customization/customization_cm_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "CMLabel", 
    "ConfirmC11nSellMeta", 
    "ContextMenu", 
    "CustomizationCMHandler", 
    "DialogsInterface", 
    "EventSystemEntity", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "SequenceIDGenerator", 
    "absolute_import", 
    "adisp_process", 
    "customizationPreview", 
    "dependency", 
    "getAvailableForSellCustomizationCount", 
    "isCustomizationAvailableForSell", 
    "math", 
    "option"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CMLabel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTIVATE", 
    "ADD_TO_COMPARE", 
    "BUY", 
    "BUY_MORE", 
    "CONVERT_BLUEPRINT", 
    "CONVERT_BLUEPRINT_MAX", 
    "DECONSTRUCT", 
    "EXCHANGE", 
    "GO_TO_COLLECTION", 
    "INFORMATION", 
    "NATION_CHANGE", 
    "PREVIEW", 
    "PREVIEW_CUSTOMIZATION", 
    "REMOVE", 
    "RESTORE", 
    "SALE_OPTION", 
    "SELL", 
    "SHOW_BLUEPRINT", 
    "SHOW_IN_HANGAR", 
    "STATS", 
    "UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getActionVO", 
    "getActualPrices", 
    "getDefaultPrices", 
    "getDefaultValue", 
    "getEventType", 
    "getMaxAvailableItemsCount", 
    "getStepFactor", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.confirm_customization_item_dialog_meta.ConfirmC11nBuyMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getActionVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getActualPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getDefaultPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getMaxAvailableItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getStepFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.submit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, count, _, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_generateOptions", 
    "_getOptionCustomData", 
    "_initFlashValues", 
    "_isVisible", 
    "_makeOption"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._makeOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CustomizationCMHandler__itemsCache", 
    "_CustomizationCMHandler__sellItem", 
    "_CustomizationCMHandler__service", 
    "_CustomizationCMHandler__sqGen", 
    "_getOptionCustomData", 
    "_initFlashValues", 
    "preview", 
    "sell"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler._CustomizationCMHandler__sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD, count, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler.preview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler.sell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addListener", 
    "addRestriction", 
    "fireEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.addListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.addRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.fireEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.removeListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.removeRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.customizationPreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.getAvailableForSellCustomizationCount

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.isCustomizationAvailableForSell

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.option

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (order, label)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler.sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler._CustomizationCMHandler__sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler.preview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu - **INHERITS** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._makeOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.confirm_customization_item_dialog_meta.ConfirmC11nBuyMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getDefaultPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getMaxAvailableItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getStepFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getActualPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getActionVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CMLabel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity - **INHERITS** -> gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.addListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.removeRestriction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.addRestriction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.fireEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.removeListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers - **IMPORTS** -> math (Runtime module namespace reference)