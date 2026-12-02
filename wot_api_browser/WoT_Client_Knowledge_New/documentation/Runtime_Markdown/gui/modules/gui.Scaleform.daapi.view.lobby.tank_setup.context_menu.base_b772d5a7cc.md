# gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base
- **Objects:** 74
- **Updated:** 2026-12-02 11:02:12

## Objects

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BaseItemContextMenu", 
    "BaseSetupModel", 
    "BaseSlotContextMenu", 
    "BaseTankSetupContextMenu", 
    "CMLabel", 
    "CM_BUY_COLOR", 
    "ContextMenu", 
    "FIRST_SLOT", 
    "IGuiLoader", 
    "IItemsCache", 
    "ITankSetupCMHandler", 
    "NONE_ID", 
    "SECOND_SLOT", 
    "THIRD_SLOT", 
    "TankSetupCMLabel", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getOptionCustomData", 
    "_initFlashValues", 
    "_isVisible", 
    "_sendPutOnSlotAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu._sendPutOnSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "ADD_ONE_SLOT_ACTION", 
    "DECONSTRUCT_SLOT_ACTION", 
    "DEMOUNT_SLOT_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUPS_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUP_ACTION", 
    "DESTROY_SLOT_ACTION", 
    "DRAG_AND_DROP_SLOT_ACTION", 
    "RETURN_TO_STORAGE_ACTION", 
    "REVERT_SLOT_ACTION", 
    "SELECT_SLOT_ACTION", 
    "SHOW_INFO_SLOT_ACTION", 
    "SWAP_SLOTS_ACTION", 
    "UPGRADE_SLOT_ACTION", 
    "_initialize", 
    "dealPanel", 
    "filter", 
    "getDealPanelType", 
    "getFilterType", 
    "getSlots", 
    "getSlotsType", 
    "getSyncInitiator", 
    "getTabsType", 
    "onAutoRenewalChanged", 
    "onDealCancelled", 
    "onDealConfirmed", 
    "onFilterChanged", 
    "onFilterReset", 
    "onSlotAction", 
    "onTabChanged", 
    "setSlots", 
    "setSyncInitiator", 
    "tabs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_isItemInInventory", 
    "_isItemInOtherLayout", 
    "_isVisible", 
    "_sendPutOnSlotAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu._isItemInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu._isItemInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu._sendPutOnSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_getCopyVehicle", 
    "_getEmitterView", 
    "_getItem", 
    "_getOptionCustomData", 
    "_getVehicle", 
    "_getVehicleItems", 
    "_gui", 
    "_initFlashValues", 
    "_isInstalledInCurrentLayout", 
    "_isVisible", 
    "_itemsCache", 
    "_sendLastSlotAction", 
    "_sendSlotAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getCopyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getEmitterView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._isInstalledInCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._sendLastSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setupName, actionType, kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._sendSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.CMLabel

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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.CM_BUY_COLOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

13347959

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu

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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._makeOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.FIRST_SLOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

**Additional Topics:** Localization and Text

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getSelectedSetup", 
    "getVehicleItem", 
    "sendSlotAction", 
    "setLastSlotAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler.getSelectedSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler.getVehicleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler.sendSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler.setLastSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.NONE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.SECOND_SLOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.THIRD_SLOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.TankSetupCMLabel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DEMOUNT", 
    "DEMOUNT_FROM_SETUP", 
    "DEMOUNT_FROM_SETUPS", 
    "DESTROY", 
    "PUT_ON_FIRST", 
    "PUT_ON_LIST", 
    "PUT_ON_SECOND", 
    "PUT_ON_THIRD", 
    "SELECT", 
    "TAKE_OFF", 
    "UNLOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler.getSelectedSetup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler.sendSlotAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler.getVehicleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler.setLastSlotAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._sendLastSlotAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._isInstalledInCurrentLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getCopyVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._getEmitterView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu._sendSlotAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu - **INHERITS** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._makeOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.CMLabel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.TankSetupCMLabel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu._sendPutOnSlotAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu._isItemInInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu._sendPutOnSlotAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu._isItemInOtherLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.tabs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSetupModel.getSlots (Runtime class dictionary)