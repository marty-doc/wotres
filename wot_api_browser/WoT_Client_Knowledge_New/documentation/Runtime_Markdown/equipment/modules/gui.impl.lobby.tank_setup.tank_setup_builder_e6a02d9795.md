# gui.impl.lobby.tank_setup.tank_setup_builder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.tank_setup_builder
- **Objects:** 125
- **Updated:** 2026-12-02 11:13:36

## Objects

### gui.impl.lobby.tank_setup.tank_setup_builder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/tank_setup_builder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BattleBoosterInteractor", 
    "BattleBoosterSetupSubView", 
    "ConsumableInteractor", 
    "ConsumableSetupSubView", 
    "HangarTankSetupBuilder", 
    "MainTankSetupModel", 
    "OptDeviceInteractor", 
    "OptDeviceSetupSubView", 
    "ShellInteractor", 
    "ShellSetupSubView", 
    "TankSetupBuilder", 
    "TankSetupComponent", 
    "namedtuple"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_createAutoRenewal", 
    "applyQuit", 
    "buyMore", 
    "confirm", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor"
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor"
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor"
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor"
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor"
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor"
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleBoosterSetupSubView__onAdd", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_createTabsController", 
    "revertItem", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView._BattleBoosterSetupSubView__onAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView._createTabsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView.revertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView.updateSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ConsumableInteractor__installedIndices", 
    "_createAutoRenewal", 
    "applyQuit", 
    "buyMore", 
    "confirm", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ConsumableSetupSubView__onAdd", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_createTabsController", 
    "revertItem"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView._ConsumableSetupSubView__onAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView"
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView._createTabsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView.revertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.HangarTankSetupBuilder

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

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.HangarTankSetupBuilder.configureComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.HangarTankSetupBuilder"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "battleBoostersSetup", 
    "consumablesSetup", 
    "getBattleBoostersSetupType", 
    "getConsumablesSetupType", 
    "getOptDevicesSetupType", 
    "getSelectedSetup", 
    "getShellsSetupType", 
    "optDevicesSetup", 
    "setSelectedSetup", 
    "shellsSetup"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.battleBoostersSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.consumablesSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getBattleBoostersSetupType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getConsumablesSetupType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getOptDevicesSetupType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getSelectedSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getShellsSetupType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.optDevicesSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.setSelectedSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.shellsSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_OptDeviceInteractor__canInstall", 
    "changeSlotItem", 
    "confirm", 
    "deconstructProcess", 
    "demountItem", 
    "demountProcess", 
    "getVehicleAfterInstall", 
    "revert", 
    "setItemInCurrentLayout", 
    "showExitConfirmDialog", 
    "swapSlots", 
    "updateAmmunitionPanelChangedItems", 
    "updateFrom", 
    "upgradeModule"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor._OptDeviceInteractor__canInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.changeSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.deconstructProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.demountItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.demountProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.setItemInCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.swapSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.updateAmmunitionPanelChangedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.upgradeModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_OptDeviceSetupSubView__onDemountItem", 
    "_OptDeviceSetupSubView__onUpgradeItem", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_createFilter", 
    "_createTabsController", 
    "_introductionUpdate", 
    "_onDeconstructed", 
    "_onGetMoreCurrency", 
    "_onIntroPassed", 
    "_removeListeners", 
    "_selectItem", 
    "_setTab", 
    "_updateItemByFilter", 
    "_updateSlots", 
    "_updateTabs", 
    "revertItem", 
    "update", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._OptDeviceSetupSubView__onDemountItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._OptDeviceSetupSubView__onUpgradeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._createFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._createTabsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._introductionUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._onDeconstructed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deconstructedItemsOnVehicle, upgradItemPair)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._onGetMoreCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._onIntroPassed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._selectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._setTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._updateItemByFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._updateSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._updateTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView.revertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView.updateSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_createAutoRenewal", 
    "_playerLayout", 
    "_resetPlayerLayout", 
    "affectsTTC", 
    "applyQuit", 
    "changeShell", 
    "changeSlotsOrderByIntCD", 
    "confirm", 
    "getChangedList", 
    "getCurrentLayout", 
    "getCurrentShellSlotID", 
    "getInstalledLayout", 
    "getName", 
    "getPlayerLayout", 
    "getSetupLayout", 
    "getVehicleAfterInstall", 
    "hasChanged", 
    "isPlayerLayout", 
    "revert", 
    "setItem", 
    "showExitConfirmDialog", 
    "swapSlots", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor._resetPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.affectsTTC

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.changeShell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.changeSlotsOrderByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newShellIntCDsOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getChangedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getCurrentShellSlotID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Vehicles, Ballistics and Shells, User Interface

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.hasChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.isPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** User Interface, Ballistics and Shells, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.swapSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ShellSetupSubView__onItemsSyncCompleted", 
    "_ShellSetupSubView__onShellUpdate", 
    "_ShellSetupSubView__onShowItemInfo", 
    "_ShellSetupSubView__onSwapSlots", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_createTabsController", 
    "_getDealPanel", 
    "_removeListeners", 
    "_updateSlots", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView"
  ]
}

**Additional Topics:** User Interface, Ballistics and Shells, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._ShellSetupSubView__onItemsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView"
}

**Additional Topics:** User Interface, Ballistics and Shells, Client-Server Communication, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._ShellSetupSubView__onShellUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView"
}

**Additional Topics:** User Interface, Ballistics and Shells, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._ShellSetupSubView__onShowItemInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView"
}

**Additional Topics:** User Interface, Ballistics and Shells, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._ShellSetupSubView__onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView"
}

**Additional Topics:** User Interface, Ballistics and Shells, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView"
}

**Additional Topics:** User Interface, Ballistics and Shells, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._createTabsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView"
}

**Additional Topics:** User Interface, Ballistics and Shells, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._getDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView"
}

**Additional Topics:** User Interface, Ballistics and Shells, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._updateSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView"
}

**Additional Topics:** User Interface, Ballistics and Shells, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView.updateSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView"
}

**Additional Topics:** User Interface, Ballistics and Shells, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_TankSetupBuilder__viewModelClazz", 
    "_vehItem", 
    "addComponent", 
    "build", 
    "clear", 
    "configureBuild", 
    "configureComponents", 
    "getViewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.addComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components, subModel, subView, interactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.configureBuild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.configureComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder"
}

**Additional Topics:** User Interface, Entities and Components, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_TankSetupComponent(subModel, subViewClazz, interactor)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "interactor", 
    "subModel", 
    "subViewClazz"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _TankSetupComponent object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _TankSetupComponent object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent.interactor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent.subModel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent.subViewClazz

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.tank_setup_builder.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView - **INHERITS** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView._BattleBoosterSetupSubView__onAdd (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView.revertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **INHERITS** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._selectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._updateItemByFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._onDeconstructed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._createFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._introductionUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView.revertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._OptDeviceSetupSubView__onDemountItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._onIntroPassed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._setTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._updateTabs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._onGetMoreCurrency (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._OptDeviceSetupSubView__onUpgradeItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getShellsSetupType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.shellsSetup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.battleBoostersSetup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getConsumablesSetupType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.setSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getBattleBoostersSetupType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getOptDevicesSetupType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.optDevicesSetup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.consumablesSetup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView - **INHERITS** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView._ConsumableSetupSubView__onAdd (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView.revertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.HangarTankSetupBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.HangarTankSetupBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.HangarTankSetupBuilder.configureComponents (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor._OptDeviceInteractor__canInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.setItemInCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.demountItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.deconstructProcess (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.upgradeModule (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.updateAmmunitionPanelChangedItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.demountProcess (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView - **INHERITS** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._ShellSetupSubView__onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._ShellSetupSubView__onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._ShellSetupSubView__onItemsSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._ShellSetupSubView__onShellUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.getViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.configureBuild (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.configureComponents (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.addComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.build (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent.subViewClazz (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent._make (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent.subModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent._replace (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent.interactor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent._asdict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.changeSlotsOrderByIntCD (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor._resetPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.isPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getCurrentShellSlotID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.hasChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getChangedList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.changeShell (Runtime class dictionary)