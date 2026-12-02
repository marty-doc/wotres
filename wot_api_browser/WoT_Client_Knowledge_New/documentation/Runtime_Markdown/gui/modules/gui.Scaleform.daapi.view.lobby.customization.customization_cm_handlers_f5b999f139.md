# gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers
- **Objects:** 171
- **Updated:** 2026-12-02 11:01:12

## Objects

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/customization_cm_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ACTION_TOOLTIPS_TYPE", 
    "AbstractContextMenuHandler", 
    "ConfirmC11nBuyMeta", 
    "ConfirmC11nSellMeta", 
    "CustomizationItemCMHandler", 
    "CustomizationModeSource", 
    "CustomizationModes", 
    "CustomizationOptions", 
    "DialogsInterface", 
    "EDITABLE_STYLE_IRREMOVABLE_TYPES", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "ITEM_PRICE_EMPTY", 
    "MENU", 
    "SEASON_TYPE_TO_NAME", 
    "SeasonType", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "first", 
    "g_currentVehicle", 
    "getItemPricesVO", 
    "isItemUsedUp", 
    "logging", 
    "packActionTooltipData"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ACTION_TOOLTIPS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AMMO", 
    "BOOSTER", 
    "CAMOUFLAGE", 
    "ECONOMICS", 
    "EMBLEMS", 
    "ITEM", 
    "RENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_AbstractContextMenuHandler__makeOptDataDefaults", 
    "_clearFlashValues", 
    "_dispatchChanges", 
    "_generateOptions", 
    "_initFlashValues", 
    "_makeItem", 
    "_makeSeparator", 
    "app", 
    "cmProxy", 
    "fini", 
    "getCMInfo", 
    "getOptions", 
    "makeItem", 
    "onOptionSelect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler._AbstractContextMenuHandler__makeOptDataDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (optInitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler._clearFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler._dispatchChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler._makeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler._makeSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler.cmProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler.getCMInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler.getOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler.makeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler.onOptionSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_ConfirmC11nBuyMeta__getMaxCount", 
    "_ConfirmC11nBuyMeta__soundEventChecker", 
    "destroy", 
    "getActionVO", 
    "getActualPrices", 
    "getCancelButtonLabel", 
    "getCurrency", 
    "getDefaultPrices", 
    "getDefaultValue", 
    "getEventType", 
    "getItem", 
    "getMaxAvailableItemsCount", 
    "getStepFactor", 
    "getSubmitButtonLabel", 
    "getTitle", 
    "getViewScopeType", 
    "itemsCache", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.IDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta._ConfirmC11nBuyMeta__getMaxCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, currency, balance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getActionVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getActualPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getCancelButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getDefaultPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getMaxAvailableItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getStepFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getSubmitButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getViewScopeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.submit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta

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

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta.getActionVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta.getActualPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta.getDefaultPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta.getMaxAvailableItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta.getStepFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta.submit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, count, _, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_CustomizationItemCMHandler__getBuyBtn", 
    "_CustomizationItemCMHandler__getClearStyleBtn", 
    "_CustomizationItemCMHandler__getEditStyleBtn", 
    "_CustomizationItemCMHandler__getRemoveBtn", 
    "_CustomizationItemCMHandler__getRentBtn", 
    "_CustomizationItemCMHandler__getSellBtn", 
    "_CustomizationItemCMHandler__getStyleInfoBtn", 
    "_CustomizationItemCMHandler__separateItem", 
    "_generateOptions", 
    "_initFlashValues", 
    "buyItem", 
    "changeAutoRent", 
    "clearStyle", 
    "enterEditMode", 
    "fini", 
    "itemsCache", 
    "removeItemFromTank", 
    "sellItem", 
    "service", 
    "showStyleInfo"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._CustomizationItemCMHandler__getBuyBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._CustomizationItemCMHandler__getClearStyleBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._CustomizationItemCMHandler__getEditStyleBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._CustomizationItemCMHandler__getRemoveBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._CustomizationItemCMHandler__getRentBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._CustomizationItemCMHandler__getSellBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._CustomizationItemCMHandler__getStyleInfoBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._CustomizationItemCMHandler__separateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler.buyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler.changeAutoRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler.clearStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler.enterEditMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler.removeItemFromTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler.sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler.showStyleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationModeSource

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

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationModes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "BASE", 
    "BASE_STYLES", 
    "CUSTOM", 
    "STYLES", 
    "STYLE_2D", 
    "STYLE_2D_EDITABLE", 
    "STYLE_3D"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationOptions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BASE_STYLE", 
    "BUY", 
    "BUY_MORE", 
    "EDIT_STYLE", 
    "PROLONGATION_OFF", 
    "PROLONGATION_ON", 
    "REMOVE_FROM_TANK", 
    "SELL", 
    "STYLE_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.Event"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

**Additional Topics:** Hangar and Garage, Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.SeasonType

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

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.SeasonType"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers._logger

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

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.getItemPricesVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*itemPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.isItemUsedUp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.packActionTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ACTION_TOOLTIPS_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationOptions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationModes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.SeasonType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.IDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getSubmitButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getCancelButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getStepFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getMaxAvailableItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta._ConfirmC11nBuyMeta__getMaxCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getDefaultPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getViewScopeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getActualPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nBuyMeta.getActionVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler._clearFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler.app (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler.makeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler._AbstractContextMenuHandler__makeOptDataDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler._makeSeparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler.getOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler._dispatchChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler.getCMInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler.cmProxy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler._makeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.AbstractContextMenuHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.confirm_customization_item_dialog_meta.ConfirmC11nBuyMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta.getDefaultPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta.getMaxAvailableItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta.getStepFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta.getActualPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta.getActionVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ConfirmC11nSellMeta.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **INHERITS** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler.removeItemFromTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._CustomizationItemCMHandler__separateItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler.showStyleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._CustomizationItemCMHandler__getBuyBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler.buyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._CustomizationItemCMHandler__getEditStyleBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler.enterEditMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._CustomizationItemCMHandler__getSellBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler.changeAutoRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._CustomizationItemCMHandler__getStyleInfoBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._CustomizationItemCMHandler__getRemoveBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._CustomizationItemCMHandler__getRentBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler.clearStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._CustomizationItemCMHandler__getClearStyleBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationItemCMHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.CustomizationModeSource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.Event - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_cm_handlers.Event.clear (Runtime class dictionary)