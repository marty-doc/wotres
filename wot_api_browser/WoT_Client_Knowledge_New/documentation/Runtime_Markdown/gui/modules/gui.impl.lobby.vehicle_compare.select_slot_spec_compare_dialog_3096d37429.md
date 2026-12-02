# gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog
- **Objects:** 95
- **Updated:** 2026-12-02 11:14:04

## Objects

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_compare/select_slot_spec_compare_dialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "AsyncReturn", 
    "FullScreenDialogView", 
    "IVehicleComparisonBasket", 
    "R", 
    "SelectSlotSpecCompareDialog", 
    "SelectSlotSpecCompareDialogMainContent", 
    "SelectSlotSpecCompareDialogModel", 
    "SelectSlotSpecDialogMainContent", 
    "SelectSlotSpecDialogSpecModel", 
    "SlotCategories", 
    "ViewSettings", 
    "Waiting", 
    "_SLOT_IS_NOT_SELECTED_IDX", 
    "dependency", 
    "showDialog", 
    "showSingleDialogWithResultData", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.AsyncReturn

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

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_FullScreenDialogView__createCurrencyTooltip", 
    "_FullScreenDialogView__setStats", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initialize", 
    "_itemsCache", 
    "_onAccept", 
    "_onAcceptClicked", 
    "_onCancel", 
    "_onCancelClicked", 
    "_onExitClicked", 
    "_onInventoryResync", 
    "_onLoading", 
    "_removeListeners", 
    "_setBaseParams", 
    "_setTitleArgs", 
    "_stats", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._FullScreenDialogView__createCurrencyTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._FullScreenDialogView__setStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onAcceptClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onCancelClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onExitClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onInventoryResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._setBaseParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._setTitleArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arrModel, frmtArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.R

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

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_SelectSlotSpecCompareDialog__mainContent", 
    "_SelectSlotSpecCompareDialog__serverSettingsChange", 
    "_SelectSlotSpecCompareDialog__vehicle", 
    "_SelectSlotSpecCompareDialog__vehicleComparisonBasket", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdditionalData", 
    "_initialize", 
    "_onLoaded", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._SelectSlotSpecCompareDialog__serverSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogMainContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "setAvailableSpecs"
  ], 
  "bases": [
    "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogMainContent.setAvailableSpecs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, optDevices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogMainContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getMainContentType", 
    "mainContent"
  ], 
  "bases": [
    "gui.impl.gen.view_models.windows.full_screen_dialog_window_model.FullScreenDialogWindowModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel.getMainContentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel.mainContent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_SelectSlotSpecDialogMainContent__setSelectedSpecIdx", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillSpecsModel", 
    "_slotIdx", 
    "_startIdx", 
    "_vehicle", 
    "getSelectedSlot", 
    "onLoading", 
    "setAvailableSpecs", 
    "setSlots"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent._SelectSlotSpecDialogMainContent__setSelectedSpecIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, slotData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent._fillSpecsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, categories)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent.getSelectedSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent.setAvailableSpecs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, optDevices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, optDevices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "setId"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.select_slot_spec_dialog_slot_model.SelectSlotSpecDialogSlotModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SlotCategories

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings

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

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog._SLOT_IS_NOT_SELECTED_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.showDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.showSingleDialogWithResultData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._SelectSlotSpecCompareDialog__serverSettingsChange (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialog._onLoaded (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.select_slot_spec_dialog_slot_model.SelectSlotSpecDialogSlotModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel.getId (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel.setId (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogSpecModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SlotCategories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel - **INHERITS** -> gui.impl.gen.view_models.windows.full_screen_dialog_window_model.FullScreenDialogWindowModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel.mainContent (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel.getMainContentType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent._SelectSlotSpecDialogMainContent__setSelectedSpecIdx (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent.getSelectedSlot (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent.setAvailableSpecs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent.setSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecDialogMainContent._fillSpecsModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onExitClicked (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._FullScreenDialogView__createCurrencyTooltip (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._addListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._FullScreenDialogView__setStats (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onCancel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onCancelClicked (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onAccept (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._onAcceptClicked (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._setTitleArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.FullScreenDialogView._setBaseParams (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogMainContent - **INHERITS** -> gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogMainContent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.select_slot_spec_compare_dialog.SelectSlotSpecCompareDialogMainContent.setAvailableSpecs (Runtime class dictionary)