# fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter
- **Objects:** 57
- **Updated:** 2026-12-02 10:59:43

## Objects

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_vehicle_inventory_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FunAssetPacksMixin", 
    "FunRandomVehicleInventoryPresenter", 
    "FunSubModesWatcher", 
    "R", 
    "VehicleInventoryPresenter", 
    "absolute_import", 
    "getUnsuitable2queueTooltip", 
    "hasDesiredSubMode"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunRandomVehicleInventoryPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_autoSelectVehicle", 
    "createToolTip"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_inventory_presenter.VehicleInventoryPresenter", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunRandomVehicleInventoryPresenter._autoSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunRandomVehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunRandomVehicleInventoryPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunRandomVehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_VehicleInventoryPresenter__battlePass", 
    "_VehicleInventoryPresenter__getCurrentArenaBonusType", 
    "_VehicleInventoryPresenter__getTelecomRentStatus", 
    "_VehicleInventoryPresenter__invalidateSelectedVehicle", 
    "_VehicleInventoryPresenter__isTelecomRentalsEnabled", 
    "_VehicleInventoryPresenter__lobbyContext", 
    "_VehicleInventoryPresenter__onBattlePassSettingsChanged", 
    "_VehicleInventoryPresenter__onBuySlot", 
    "_VehicleInventoryPresenter__onCacheResync", 
    "_VehicleInventoryPresenter__onGoBuyVehicle", 
    "_VehicleInventoryPresenter__onGoRecoverVehicle", 
    "_VehicleInventoryPresenter__onSelectVehicle", 
    "_VehicleInventoryPresenter__onTelecomPendingRentChanged", 
    "_VehicleInventoryPresenter__onTokensUpdated", 
    "_VehicleInventoryPresenter__onVehicleChanged", 
    "_VehicleInventoryPresenter__updateModel", 
    "_VehicleInventoryPresenter__updateSelectedModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_autoSelectVehicle", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getIsBpEntityValid", 
    "_itemsCache", 
    "_onLoading", 
    "createToolTipContent", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__getCurrentArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__getTelecomRentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__invalidateSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Security and Validation, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__isTelecomRentalsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onBattlePassSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onBuySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoBuyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoRecoverVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onTelecomPendingRentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__updateSelectedModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._autoSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._getIsBpEntityValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.getUnsuitable2queueTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parent, event, validationResult, resPath, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.hasDesiredSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

## Relationships

- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__isTelecomRentalsEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._getIsBpEntityValid (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._getCallbacks (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onCacheResync (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onBattlePassSettingsChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onTokensUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onVehicleChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__getTelecomRentStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoBuyVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onSelectVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._autoSelectVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__updateSelectedModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__getCurrentArenaBonusType (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoRecoverVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onTelecomPendingRentChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onBuySlot (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__updateModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter.onPrbEntitySwitched (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__invalidateSelectedVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunRandomVehicleInventoryPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_inventory_presenter.VehicleInventoryPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunRandomVehicleInventoryPresenter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunRandomVehicleInventoryPresenter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunRandomVehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunRandomVehicleInventoryPresenter.createToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunRandomVehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunRandomVehicleInventoryPresenter._autoSelectVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicle_inventory_presenter.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)