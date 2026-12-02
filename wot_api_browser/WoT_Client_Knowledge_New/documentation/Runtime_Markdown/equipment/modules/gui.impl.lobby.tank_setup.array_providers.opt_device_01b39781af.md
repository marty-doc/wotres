# gui.impl.lobby.tank_setup.array_providers.opt_device

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.array_providers.opt_device
- **Objects:** 298
- **Updated:** 2026-12-02 11:13:24

## Objects

### gui.impl.lobby.tank_setup.array_providers.opt_device

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "ArrayOptDeviceProvider", 
    "BaseArrayProvider", 
    "BaseOptDeviceProvider", 
    "BonusModel", 
    "BonusValueModel", 
    "DeconstructItemModel", 
    "DeconstructOptDeviceOnVehicleProvider", 
    "DeconstructOptDeviceStorageProvider", 
    "DeluxeOptDeviceProvider", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "ItemHighlightTypes", 
    "ListTypes", 
    "ModernisedOptDeviceProvider", 
    "OptDeviceSlotModel", 
    "R", 
    "REQ_CRITERIA", 
    "SimpleOptDeviceProvider", 
    "SlotCategories", 
    "SpecializationModel", 
    "TrophyOptDeviceProvider", 
    "VehicleBaseArrayProvider", 
    "ZERO_MONEY", 
    "_getInstalledSet", 
    "_getModernizedInstalledList", 
    "_logger", 
    "backport", 
    "chain", 
    "dependency", 
    "fillVehicleInfo", 
    "first", 
    "getCategoriesMask", 
    "izip", 
    "logging", 
    "partial", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_fillBonuses", 
    "_fillEffects", 
    "_fillVehicle", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._fillBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._fillEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider"
}

**Additional Topics:** Visual Effects, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._fillVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_BaseArrayProvider__items", 
    "_getCriteria", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "_itemsCache", 
    "_sortItems", 
    "createArray", 
    "createSlot", 
    "fillArray", 
    "getItemViewModel", 
    "getItems", 
    "getItemsList", 
    "hasUnfitItems", 
    "updateArray", 
    "updateItems", 
    "updateSlot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider._getCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider._sortItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.createArray

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.fillArray

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.getItemViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.getItemsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.hasUnfitItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.updateArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, array, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.updateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BaseOptDeviceProvider__getAppropriateCategories", 
    "_fillBonuses", 
    "_fillEffects", 
    "_fillSpecializations", 
    "_fillWotPlusStatus", 
    "_getEquipment", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "_wotPlusController", 
    "createSlot", 
    "getItemViewModel", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._BaseOptDeviceProvider__getAppropriateCategories

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._fillBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._fillEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
}

**Additional Topics:** Visual Effects, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._fillSpecializations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._fillWotPlusStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._getEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider.getItemViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getLocaleName", 
    "getValues", 
    "getValuesType", 
    "setLocaleName", 
    "setValues"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.getLocaleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.getValuesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.setLocaleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.setValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MUL_VALUE", 
    "_initialize", 
    "getIsDebuff", 
    "getValue", 
    "getValueKey", 
    "getValueType", 
    "setIsDebuff", 
    "setValue", 
    "setValueKey", 
    "setValueType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.getIsDebuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.getValueKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.getValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.setIsDebuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.setValueKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.setValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_initialize", 
    "bonuses", 
    "getBonusesType", 
    "getDeviceID", 
    "getDeviceImage", 
    "getDeviceLevel", 
    "getDeviceName", 
    "getEffect", 
    "getEquipCoinsForDeconstruction", 
    "getSelectedCount", 
    "getStorageCount", 
    "getVehicleInfoType", 
    "setDeviceID", 
    "setDeviceImage", 
    "setDeviceLevel", 
    "setDeviceName", 
    "setEffect", 
    "setEquipCoinsForDeconstruction", 
    "setSelectedCount", 
    "setStorageCount", 
    "vehicleInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getDeviceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getDeviceImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getDeviceLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getDeviceName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getEquipCoinsForDeconstruction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getSelectedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getStorageCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getVehicleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setDeviceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setDeviceImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setDeviceLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setDeviceName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setEquipCoinsForDeconstruction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setSelectedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setStorageCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.vehicleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_fillSelectedCount", 
    "_getItemSortKey", 
    "getFilterFunc", 
    "getItemViewModel", 
    "getItemsList", 
    "getTotalPrice", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider"
  ]
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider._fillSelectedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, itemPair, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.getFilterFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, upgradedPair)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.getItemViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider"
}

**Additional Topics:** User Interface, Vehicles, Battle Modes and Scenarios

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.getItemsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.getTotalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, itemPair, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_fillSelectedCount", 
    "_fillStorageCount", 
    "_getCriteria", 
    "getFilterFunc", 
    "getItemViewModel", 
    "getLimit", 
    "getTotalPrice", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider._fillSelectedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider._fillStorageCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider._getCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.getFilterFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, upgradedPair)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.getItemViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.getLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, upgradedPair)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.getTotalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_lobbyCtx", 
    "createSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider._fillHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController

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

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Vehicles, Crew and Skills, Entities and Components, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Vehicles, Crew and Skills, Entities and Components, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Security and Validation

### gui.impl.lobby.tank_setup.array_providers.opt_device.ItemHighlightTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_REPLACE", 
    "BUILT_IN_EQUIPMENT", 
    "EMPTY", 
    "EQUIPMENT_PLUS", 
    "INCOMPATIBLE_EQUIPMENT", 
    "MODERNIZED", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "OPTIONAL_DEVICE", 
    "POST_PROGRESSION_MODIFICATION", 
    "PROGRESSION_STYLE_UPGRADED", 
    "TROPHY", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ItemHighlightTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ItemHighlightTypes"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ListTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ON_VEHICLE", 
    "STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_sortItems", 
    "createSlot", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider._fillHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider._sortItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_initialize", 
    "bonuses", 
    "getActiveSpecsMask", 
    "getBonusesType", 
    "getDestroyTooltipBodyPath", 
    "getEffect", 
    "getIsModernized", 
    "getIsTrophy", 
    "getIsUpgradable", 
    "getLevel", 
    "getSpecializationsType", 
    "getWithDescription", 
    "setActiveSpecsMask", 
    "setDestroyTooltipBodyPath", 
    "setEffect", 
    "setIsModernized", 
    "setIsTrophy", 
    "setIsUpgradable", 
    "setLevel", 
    "setWithDescription", 
    "specializations"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getActiveSpecsMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getDestroyTooltipBodyPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, File System and Packages, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getIsModernized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getIsTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getIsUpgradable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getSpecializationsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getWithDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setActiveSpecsMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setDestroyTooltipBodyPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, File System and Packages, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setIsModernized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setIsTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setIsUpgradable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setWithDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.specializations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.SimpleOptDeviceProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getItemCriteria"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.SimpleOptDeviceProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.SimpleOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.SlotCategories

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "EMPTY", 
    "_initialize", 
    "getIsClickable", 
    "getIsCorrect", 
    "getName", 
    "setIsClickable", 
    "setIsCorrect", 
    "setName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.getIsClickable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.getIsCorrect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.setIsClickable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.setIsCorrect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_isInstallAllowed", 
    "_sortItems", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._fillHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._isInstallAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._sortItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_VehicleBaseArrayProvider__hasUnfitItems", 
    "_fillBuyPrice", 
    "_fillBuyStatus", 
    "_fillStatus", 
    "_getCriteria", 
    "_getCurrentLayout", 
    "_getInstalledLayout", 
    "_getItemCriteria", 
    "_getSetupLayout", 
    "_getVehicle", 
    "_interactor", 
    "_isInstallAllowed", 
    "_mayInstall", 
    "createSlot", 
    "getItemsList", 
    "getUnfilteredItemsList", 
    "hasUnfitItems", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider"
  ]
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._fillBuyPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._fillBuyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, isInstalledOrMounted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._fillStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._isInstallAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.getItemsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.getUnfilteredItemsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.hasUnfitItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.array_providers.opt_device._getInstalledSet

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device._getModernizedInstalledList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.chain"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.chain"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.fillVehicleInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.getCategoriesMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (categories)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.izip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.izip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.izip"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.opt_device.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.getItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.getFilterFunc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.getTotalPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider._fillSelectedCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ItemHighlightTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ItemHighlightTypes - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.chain - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.chain.from_iterable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.chain - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.chain.next (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ListTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.getFilterFunc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.getTotalPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider._fillStorageCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider._getCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.getLimit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider._fillSelectedCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.izip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.izip - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.izip.next (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._isInstallAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._sortItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setDeviceLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setStorageCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getDeviceID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getStorageCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setDeviceID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setDeviceImage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getSelectedCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getEffect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getDeviceLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setEquipCoinsForDeconstruction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setDeviceName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getDeviceName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setEffect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.bonuses (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getEquipCoinsForDeconstruction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setSelectedCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getDeviceImage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.vehicleInfo (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SlotCategories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.array_providers.opt_device - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SimpleOptDeviceProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SimpleOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.SimpleOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.getValueType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.setValueKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.getValueKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.getIsDebuff (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.setIsDebuff (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.setValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.setValueType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.getItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.fillArray (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.getItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider._getCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider._sortItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider._getItemTypeID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.hasUnfitItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.updateItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.updateArray (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.createArray (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.setName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.setIsClickable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.getIsClickable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.setIsCorrect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.getIsCorrect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider._sortItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.setValues (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.getValues (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.setLocaleName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.getLocaleName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.getValuesType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setActiveSpecsMask (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getDestroyTooltipBodyPath (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getIsModernized (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setIsUpgradable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getEffect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getSpecializationsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setEffect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setWithDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getActiveSpecsMask (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getIsUpgradable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.bonuses (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setIsTrophy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setDestroyTooltipBodyPath (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getWithDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getIsTrophy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setIsModernized (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.specializations (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._getItemTypeID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._fillEffects (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._fillBonuses (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._fillVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._fillSpecializations (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._getEquipment (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._getItemTypeID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._BaseOptDeviceProvider__getAppropriateCategories (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._fillWotPlusStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._fillBonuses (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._fillEffects (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.getItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._fillBuyStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._isInstallAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._fillBuyPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._fillStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.hasUnfitItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._mayInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.getUnfilteredItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)