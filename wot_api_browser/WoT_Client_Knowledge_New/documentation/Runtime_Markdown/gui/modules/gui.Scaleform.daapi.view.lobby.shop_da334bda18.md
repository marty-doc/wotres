# gui.Scaleform.daapi.view.lobby.shop

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.shop
- **Objects:** 37
- **Updated:** 2026-12-02 11:01:56

## Objects

### gui.Scaleform.daapi.view.lobby.shop

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/shop/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GroupedViewSettings", 
    "PackageBusinessHandler", 
    "RentalTermSelectionPopover", 
    "SHOP_ALIASES", 
    "ScopeTemplates", 
    "ShopPackageBusinessHandler", 
    "VehicleSellConfirmationPopover", 
    "WindowLayer", 
    "absolute_import", 
    "app_settings", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "rental_term_selection_popover", 
    "vehicle_sell_confirmation_popover"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getDAAPIObject", 
    "replaceSettings", 
    "toImmutableSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings.getDAAPIObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings.replaceSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings.toImmutableSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_PackageBusinessHandler__counter", 
    "_PackageBusinessHandler__getContainer", 
    "_PackageBusinessHandler__loadViewHandler", 
    "_app", 
    "_appNS", 
    "_listeners", 
    "_scope", 
    "bringViewToFront", 
    "findViewByAlias", 
    "findViewByName", 
    "fini", 
    "getAppNS", 
    "getScope", 
    "init", 
    "loadView", 
    "loadViewByCtxEvent", 
    "loadViewBySharedEvent", 
    "loadViewWithDefName", 
    "loadViewWithGenName", 
    "setApp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.bringViewToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.findViewByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.findViewByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.getAppNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadViewByCtxEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadViewBySharedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadViewWithDefName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadViewWithGenName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.setApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_RentalTermSelectionPopover__getInitialVO", 
    "_RentalTermSelectionPopover__onItemCacheSyncCompleted", 
    "_populate", 
    "itemsCache", 
    "selectTerm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover._RentalTermSelectionPopover__getInitialVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover._RentalTermSelectionPopover__onItemCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover.selectTerm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.SHOP_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "RENTAL_TERM_SELECTION_POPOVER_ALIAS", 
    "VEHICLE_SELL_CONFIRMATION_POPOVER_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.ShopPackageBusinessHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleSellConfirmationPopover__getInitialVO", 
    "_populate", 
    "confirmTradeIn", 
    "itemsCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleSellConfirmationPopoverMeta.VehicleSellConfirmationPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover._VehicleSellConfirmationPopover__getInitialVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover.confirmTradeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shop.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shop.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleSellConfirmationPopoverMeta.VehicleSellConfirmationPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover._VehicleSellConfirmationPopover__getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover.confirmTradeIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover - **INHERITS** -> gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover.selectTerm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover._RentalTermSelectionPopover__onItemCacheSyncCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover._RentalTermSelectionPopover__getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.getScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.setApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop.SHOP_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop - **IMPORTS** -> gui.app_loader.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop.ShopPackageBusinessHandler - **INHERITS** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)