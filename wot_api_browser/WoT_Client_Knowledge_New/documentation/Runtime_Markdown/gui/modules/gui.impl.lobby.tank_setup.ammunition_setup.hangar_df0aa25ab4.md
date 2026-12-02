# gui.impl.lobby.tank_setup.ammunition_setup.hangar

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.ammunition_setup.hangar
- **Objects:** 118
- **Updated:** 2026-12-02 11:13:21

## Objects

### gui.impl.lobby.tank_setup.ammunition_setup.hangar

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/hangar.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BaseHangarAmmunitionSetupView", 
    "HangarAmmunitionPanel", 
    "HangarAmmunitionSetupView", 
    "HangarMainTankSetupView", 
    "HangarTankSetupBuilder", 
    "IGlobalListener", 
    "IWotPlusController", 
    "OptionalDevicesAssistantView", 
    "QUEUE_TYPE", 
    "_logger", 
    "dependency", 
    "g_currentVehicle", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_BaseHangarAmmunitionSetupView__blur", 
    "_BaseHangarAmmunitionSetupView__closeConfirmatorHelper", 
    "_BaseHangarAmmunitionSetupView__createCopyVehicle", 
    "_BaseHangarAmmunitionSetupView__moneyCache", 
    "_BaseHangarAmmunitionSetupView__onAnimationEnd", 
    "_BaseHangarAmmunitionSetupView__onCloseView", 
    "_BaseHangarAmmunitionSetupView__onDragDropSwap", 
    "_BaseHangarAmmunitionSetupView__onResized", 
    "_BaseHangarAmmunitionSetupView__onSpecializationSelect", 
    "_BaseHangarAmmunitionSetupView__onViewRendered", 
    "_BaseHangarAmmunitionSetupView__updateTTC", 
    "_VIEW_FLAG", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_closeConfirmator", 
    "_closeWindow", 
    "_createAmmunitionPanel", 
    "_createBlur", 
    "_createMainTankSetup", 
    "_createVehicleItem", 
    "_finalize", 
    "_getBackportContextMenuData", 
    "_getBackportTooltipData", 
    "_getEquipmentsPairs", 
    "_initialize", 
    "_isClosed", 
    "_lobbyContext", 
    "_onAcceptComplete", 
    "_onClose", 
    "_onLoading", 
    "_onSyncCompleted", 
    "_previousSectionName", 
    "_recreateVehicleItem", 
    "_recreateVehicleSetups", 
    "_removeListeners", 
    "_updateAmmunitionPanel", 
    "createToolTipContent", 
    "getSelectedSetup", 
    "getVehicleItem", 
    "onAnimationEnd", 
    "onClose", 
    "prbDispatcher", 
    "sendSlotAction", 
    "setLastSlotAction"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__createCopyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Animation, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onCloseView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onDragDropSwap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onResized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onSpecializationSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onViewRendered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Graphics and Rendering, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__updateTTC

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._closeConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._closeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._createAmmunitionPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._createBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._createMainTankSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._createVehicleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._getBackportContextMenuData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._getBackportTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._getEquipmentsPairs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._onAcceptComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._recreateVehicleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._recreateVehicleSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._updateAmmunitionPanel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.getSelectedSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.getVehicleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.sendSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.setLastSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_HangarAmmunitionPanel__markHintUsed", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController", 
    "_settingsCore", 
    "onChangeSetupLayoutIndex"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel._HangarAmmunitionPanel__markHintUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel.onChangeSetupLayoutIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_HangarAmmunitionSetupView__getTankSetupBuilder", 
    "_HangarAmmunitionSetupView__onWotPlusDataChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionPanel", 
    "_createMainTankSetup", 
    "_createOptionalDevicesAssistantPanel", 
    "_finalize", 
    "_initialize", 
    "_wotPlusController"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._HangarAmmunitionSetupView__getTankSetupBuilder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._HangarAmmunitionSetupView__onWotPlusDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabledVal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._createAmmunitionPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._createMainTankSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._createOptionalDevicesAssistantPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_doSwitch", 
    "currentInteractor"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView._doSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView.currentInteractor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarTankSetupBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "configureComponents"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarTankSetupBuilder.configureComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarTankSetupBuilder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Vehicles, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Vehicles, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_OptionalDevicesAssistantView__createPreset", 
    "_OptionalDevicesAssistantView__isSuitableVehicle", 
    "_OptionalDevicesAssistantView__isVehicleDataAvailable", 
    "_OptionalDevicesAssistantView__onDataChanged", 
    "_OptionalDevicesAssistantView__onPresetSelected", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_comp7onslaughtCtrl", 
    "_fillVehicleLoadoutsData", 
    "_itemsCache", 
    "_queueType", 
    "_removeListeners", 
    "_wotPlusCtrl", 
    "fillModel", 
    "onLoading", 
    "showHiddenState", 
    "showNoDataState", 
    "updateVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__createPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetType, resultType, resultVehicle, loadouts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isVehicleDataAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onPresetSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._fillVehicleLoadoutsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadouts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.showHiddenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.showNoDataState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Matchmaker and Matchmaking, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar._logger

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics, Vehicles

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.g_currentVehicle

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

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.tank_setup.ammunition_setup.hangar - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView - **INHERITS** -> gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView._doSwitch (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView.currentInteractor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarTankSetupBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarTankSetupBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarTankSetupBuilder.configureComponents (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView - **INHERITS** -> gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._createMainTankSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._HangarAmmunitionSetupView__getTankSetupBuilder (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._createOptionalDevicesAssistantPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._createAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._HangarAmmunitionSetupView__onWotPlusDataChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **INHERITS** -> gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._getEquipmentsPairs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onViewRendered (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__updateTTC (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._onClose (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._recreateVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._createBlur (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onCloseView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._createVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._createMainTankSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._recreateVehicleSetups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.sendSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onDragDropSwap (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onResized (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.getVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._createAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__createCopyVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._closeConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._updateAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._getBackportContextMenuData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onAnimationEnd (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onSpecializationSelect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.setLastSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._closeWindow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel - **INHERITS** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel.onChangeSetupLayoutIndex (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel._HangarAmmunitionPanel__markHintUsed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._fillVehicleLoadoutsData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.showHiddenState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isSuitableVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isVehicleDataAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__createPreset (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onPresetSelected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.fillModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.showNoDataState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onDataChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)