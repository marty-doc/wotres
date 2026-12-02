# gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog
- **Objects:** 90
- **Updated:** 2026-12-02 11:13:29

## Objects

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/dialogs/opt_device_sell_dialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "CachedBlur", 
    "Currency", 
    "IItemsCache", 
    "MAX_ITEMS_FOR_OPERATION", 
    "ModuleSeller", 
    "ModuleType", 
    "OptDeviceSellDialog", 
    "OptDeviceSellDialogWindow", 
    "R", 
    "SellViewModel", 
    "SystemMessages", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowLayer", 
    "_initItem", 
    "decorators", 
    "dependency", 
    "g_clientUpdateManager", 
    "initBalance", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur._CachedBlur__updateRects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur.addRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur.changeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur.removeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.Currency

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.Currency"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.MAX_ITEMS_FOR_OPERATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleSeller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getOpPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleTradeProcessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleSeller._getOpPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleSeller"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleSeller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleSeller"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Missions and Objectives, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleSeller._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleSeller"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IMPROVED", 
    "STANDARD", 
    "TROPHY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleType"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_OptDeviceSellDialog__addListeners", 
    "_OptDeviceSellDialog__device", 
    "_OptDeviceSellDialog__itemsCache", 
    "_OptDeviceSellDialog__onClose", 
    "_OptDeviceSellDialog__onMoneyUpdated", 
    "_OptDeviceSellDialog__onSell", 
    "_OptDeviceSellDialog__removeListeners", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog._OptDeviceSellDialog__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog._OptDeviceSellDialog__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog._OptDeviceSellDialog__onMoneyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog._OptDeviceSellDialog__onSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog._OptDeviceSellDialog__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialogWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_OptDeviceSellDialogWindow__blur", 
    "_finalize"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialogWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialogWindow"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.R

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

**Additional Topics:** Equipment and Consumables, XML and Game Configuration, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "equipment", 
    "equipmentPrice", 
    "getBalance", 
    "getBalanceType", 
    "getEquipmentPriceType", 
    "getEquipmentType", 
    "getModuleType", 
    "onClose", 
    "onSell", 
    "setBalance", 
    "setModuleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.dialogs.dialog_template_view_model.DialogTemplateViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.equipment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.equipmentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.getBalanceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.getEquipmentPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.getEquipmentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.getModuleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.setBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.setModuleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl"
}

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl"
}

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowLayer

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog._initItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModel, device, currency)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Vehicles

### gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.initBalance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (balanceArray, currencies, itemsCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialogWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialogWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel - **INHERITS** -> gui.impl.gen.view_models.views.dialogs.dialog_template_view_model.DialogTemplateViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.setBalance (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.equipmentPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.getEquipmentType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.equipment (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.getBalanceType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.getBalance (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.getModuleType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.setModuleType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.SellViewModel.getEquipmentPriceType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleSeller - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleTradeProcessor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleSeller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleSeller._successHandler (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleSeller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleSeller._getOpPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleSeller - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleSeller._request (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur.addRect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur.enable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur.removeRect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur.enabled (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur.disable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur.changeRect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.CachedBlur.config (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.Currency - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.Currency - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.Currency - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog._OptDeviceSellDialog__removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog._OptDeviceSellDialog__addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog._OptDeviceSellDialog__onMoneyUpdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog._OptDeviceSellDialog__onClose (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.OptDeviceSellDialog._OptDeviceSellDialog__onSell (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleType - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog.ModuleType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.opt_device_sell_dialog - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)