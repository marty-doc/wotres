# gui.impl.lobby.tank_setup.ammunition_setup.base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.ammunition_setup.base
- **Objects:** 112
- **Updated:** 2026-12-02 11:13:21

## Objects

### gui.impl.lobby.tank_setup.ammunition_setup.base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AmmunitionSetupViewModel", 
    "AsyncReturn", 
    "BackportContextMenuWindow", 
    "BackportTooltipWindow", 
    "BaseAmmunitionSetupView", 
    "CONTROLS", 
    "IItemsCache", 
    "ISettingsCore", 
    "R", 
    "TankSetupConstants", 
    "ViewImpl", 
    "ViewStatus", 
    "await_callback", 
    "dependency", 
    "playOptDeviceSlotEnter", 
    "setLastSlotAction", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_initialize", 
    "ammunitionPanel", 
    "getAmmunitionPanelType", 
    "getIsReady", 
    "getLastSlotActionType", 
    "getOptionalDevicesAssistantType", 
    "getRoleSkillSlotType", 
    "getShow", 
    "getTankSetupType", 
    "getVehicleInfoType", 
    "lastSlotAction", 
    "onAnimationEnd", 
    "onClose", 
    "onResized", 
    "onViewRendered", 
    "optionalDevicesAssistant", 
    "roleSkillSlot", 
    "setIsReady", 
    "setShow", 
    "tankSetup", 
    "vehicleInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.ammunitionPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getAmmunitionPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getIsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getLastSlotActionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getOptionalDevicesAssistantType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getRoleSkillSlotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getTankSetupType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getVehicleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.lastSlotAction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.optionalDevicesAssistant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.roleSkillSlot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.setIsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.setShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.tankSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.vehicleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BackportTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "_BaseAmmunitionSetupView__onSettingsApplied", 
    "_BaseAmmunitionSetupView__settingsCore", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_ammunitionPanel", 
    "_createAmmunitionPanel", 
    "_createMainTankSetup", 
    "_createOptionalDevicesAssistantPanel", 
    "_createVehicleItem", 
    "_doChangeSetupLayoutIndex", 
    "_finalize", 
    "_getBackportContextMenuData", 
    "_getBackportTooltipData", 
    "_initialize", 
    "_itemsCache", 
    "_onChangeSetupIndex", 
    "_onClose", 
    "_onLoading", 
    "_onPanelSelected", 
    "_onPanelSlotClear", 
    "_onSlotAction", 
    "_onVehicleItemUpdated", 
    "_optionalDevicesAssistant", 
    "_recreateVehicleItem", 
    "_recreateVehicleSetups", 
    "_removeListeners", 
    "_removeOptionalDevicesAssistantPanel", 
    "_resetVehicleItem", 
    "_resetVehicleSetups", 
    "_tankSetup", 
    "_updateAmmunitionPanel", 
    "_vehItem", 
    "canQuit", 
    "createContextMenu", 
    "createToolTip", 
    "hasChanged", 
    "tankSetup", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._BaseAmmunitionSetupView__onSettingsApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._createAmmunitionPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._createMainTankSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._createOptionalDevicesAssistantPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._createVehicleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._doChangeSetupLayoutIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._getBackportContextMenuData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._getBackportTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onChangeSetupIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onPanelSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onPanelSlotClear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onVehicleItemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._recreateVehicleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._recreateVehicleSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._removeOptionalDevicesAssistantPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._resetVehicleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._resetVehicleSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._updateAmmunitionPanel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.canQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.hasChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.tankSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.CONTROLS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BACK_DRAFT_INVERSION", 
    "KEYBOARD", 
    "KEYBOARD_IMPORTANT_BINDS", 
    "MOUSE_ARCADE_SENS", 
    "MOUSE_ASSIST_AIM_SENS", 
    "MOUSE_FREECAM_SENS", 
    "MOUSE_HORZ_INVERSION", 
    "MOUSE_SNIPER_SENS", 
    "MOUSE_STRATEGIC_SENS", 
    "MOUSE_VERT_INVERSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache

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

### gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.base.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.TankSetupConstants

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.TankSetupConstants"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.playOptDeviceSlotEnter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, slotID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.setLastSlotAction

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.base.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.ammunition_setup.base.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onPanelSelected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onPanelSlotClear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onClose (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._updateAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._createVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._createMainTankSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._recreateVehicleSetups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._recreateVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.canQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._resetVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._createAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._BaseAmmunitionSetupView__onSettingsApplied (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onChangeSetupIndex (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onVehicleItemUpdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.tankSetup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._doChangeSetupLayoutIndex (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._getBackportContextMenuData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._resetVehicleSetups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._removeOptionalDevicesAssistantPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._createOptionalDevicesAssistantPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.hasChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.CONTROLS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getIsReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.lastSlotAction (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getLastSlotActionType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.ammunitionPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getOptionalDevicesAssistantType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getTankSetupType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getShow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.setShow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.tankSetup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.optionalDevicesAssistant (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getAmmunitionPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.setIsReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getRoleSkillSlotType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.roleSkillSlot (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.vehicleInfo (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)