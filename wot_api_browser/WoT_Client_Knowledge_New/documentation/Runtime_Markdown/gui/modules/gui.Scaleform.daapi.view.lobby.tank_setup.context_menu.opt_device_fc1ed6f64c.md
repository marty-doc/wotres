# gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device
- **Objects:** 132
- **Updated:** 2026-12-02 11:02:13

## Objects

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/opt_device.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ActionsFactory", 
    "BaseEquipmentItemContextMenu", 
    "BaseEquipmentSlotContextMenu", 
    "BaseHangarEquipmentSlotContextMenu", 
    "BaseSetupModel", 
    "CMLabel", 
    "HangarOptDeviceSlotContextMenu", 
    "IWotPlusController", 
    "NONE_ID", 
    "OptDeviceItemContextMenu", 
    "OptDeviceSlotContextMenu", 
    "SequenceIDGenerator", 
    "SoundGroups", 
    "TankSetupCMLabel", 
    "TankSetupConstants", 
    "TankSetupSoundEvents", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "option", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BaseEquipmentItemContextMenu__lobbyContext", 
    "_getOptionCustomData", 
    "_isVisible", 
    "_sqGen", 
    "_upgradeEquipment", 
    "putOnFirst", 
    "putOnSecond", 
    "putOnThird", 
    "select", 
    "showInfo", 
    "upgrade"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu._upgradeEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu.putOnFirst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu.putOnSecond

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu.putOnThird

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu.select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu.upgrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BaseEquipmentSlotContextMenu__lobbyContext", 
    "_isVisible", 
    "_sqGen", 
    "_upgradeEquipment", 
    "putOnFirst", 
    "putOnSecond", 
    "putOnThird", 
    "showInfo", 
    "upgrade"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu._upgradeEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu.putOnFirst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu.putOnSecond

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu.putOnThird

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu.upgrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BaseHangarEquipmentSlotContextMenu__lobbyContext", 
    "_doPutOnAction", 
    "_getVehicle", 
    "_isVisible", 
    "_makePutOnAction", 
    "_postProcessLayoutAfterSwap", 
    "_putOnAction", 
    "_showInfo", 
    "_sqGen", 
    "_upgradeEquipment", 
    "putOnFirst", 
    "putOnSecond", 
    "putOnThird", 
    "showInfo", 
    "upgrade"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu._doPutOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu._makePutOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu._postProcessLayoutAfterSwap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu._putOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu._showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu._upgradeEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu.putOnFirst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu.putOnSecond

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu.putOnThird

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu.upgrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.CMLabel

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_deconstruct", 
    "_demountProcess", 
    "_doPutOnAction", 
    "_getVehicleItems", 
    "_initFlashValues", 
    "_isVisible", 
    "_putOnAction", 
    "_sqGen", 
    "_upgradeEquipment", 
    "_wotPlusController", 
    "deconstruct", 
    "demount", 
    "demountFromSetup", 
    "demountFromSetups", 
    "destroy"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu._deconstruct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu._demountProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu._doPutOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu._putOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu._upgradeEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu.deconstruct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu.demount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu.demountFromSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu.demountFromSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.NONE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceItemContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getVehicleItems", 
    "_initFlashValues", 
    "_sqGen", 
    "_upgradeEquipment"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentItemContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceItemContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceItemContextMenu"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceItemContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceItemContextMenu._upgradeEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceItemContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_getVehicleItems", 
    "_initFlashValues", 
    "_isVisible", 
    "_sqGen", 
    "_upgradeEquipment", 
    "_wotPlusController", 
    "deconstruct", 
    "demount", 
    "demountFromSetup", 
    "demountFromSetups", 
    "destroy", 
    "takeOff", 
    "unload"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentSlotContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu._upgradeEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu.deconstruct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu.demount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu.demountFromSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu.demountFromSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu.takeOff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.TankSetupCMLabel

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.TankSetupConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.TankSetupConstants"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.TankSetupSoundEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ACCEPT", 
    "AMMO_SINGLE_MINUS", 
    "AMMO_SINGLE_PLUS", 
    "CONSUMABLES_DEMOUNT", 
    "CONSUMABLES_MOUNT", 
    "EQUIPMENT_BONUS", 
    "EQUIPMENT_DEMOUNT", 
    "EQUIPMENT_DEMOUNT_KIT", 
    "EQUIPMENT_DESTROY", 
    "EQUIPMENT_MOUNT", 
    "EQUIPMENT_SLOT_PREFIX", 
    "EQUIPMENT_SWAP", 
    "INSTRUCTIONS_DEMOUNT", 
    "INSTRUCTIONS_EQUIP_NOT_SUITABLE", 
    "INSTRUCTIONS_MOUNT", 
    "RTPC_SHELLS_PROGRESS_BAR", 
    "SELECT_VIEW", 
    "STATE_PLACE", 
    "STATE_PLACE_ENTER", 
    "STATE_PLACE_GARAGE", 
    "VIEW_ENTER", 
    "VIEW_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.option

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (order, label)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu._getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu._upgradeEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu.putOnFirst (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu._showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu._makePutOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu._putOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu._doPutOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu.upgrade (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu.putOnThird (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu._postProcessLayoutAfterSwap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu.putOnSecond (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseHangarEquipmentSlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu.upgrade (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu.putOnThird (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu._upgradeEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu.putOnFirst (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu.putOnSecond (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentSlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu.demountFromSetup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu.deconstruct (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu._upgradeEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu.unload (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu.demountFromSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu.takeOff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceSlotContextMenu.demount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu.upgrade (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu.putOnThird (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu._upgradeEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu.putOnFirst (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu.putOnSecond (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseEquipmentItemContextMenu.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.CMLabel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.tabs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getTier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.TankSetupConstants - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.TankSetupConstants._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.TankSetupCMLabel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.TankSetupSoundEvents - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu.demount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu.deconstruct (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu._upgradeEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu._putOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu._deconstruct (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu._demountProcess (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu._doPutOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu.demountFromSetup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.HangarOptDeviceSlotContextMenu.demountFromSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceItemContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentItemContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceItemContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceItemContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.opt_device.OptDeviceItemContextMenu._upgradeEquipment (Runtime class dictionary)