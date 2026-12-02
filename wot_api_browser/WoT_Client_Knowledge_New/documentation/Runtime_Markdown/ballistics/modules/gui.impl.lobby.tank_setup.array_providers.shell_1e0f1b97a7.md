# gui.impl.lobby.tank_setup.array_providers.shell

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.array_providers.shell
- **Objects:** 58
- **Updated:** 2026-12-02 11:13:24

## Objects

### gui.impl.lobby.tank_setup.array_providers.shell

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/array_providers/shell.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BASE_SHELL_PARAMETERS", 
    "BuyPriceModelBuilder", 
    "IItemsCache", 
    "ShellProvider", 
    "ShellSlotModel", 
    "TankSetupGroupsId", 
    "VehicleBaseArrayProvider", 
    "chain", 
    "createShellSpecificationModel", 
    "dependency", 
    "getMechanicParameters", 
    "getShellParameters"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_itemsCache", 
    "fillPriceItemModel", 
    "fillPriceModel"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.PriceModelBuilder"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder._createPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder.fillPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder.fillPriceModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_fillSpecification", 
    "_itemsCache", 
    "createSlot", 
    "fillArray", 
    "getItemViewModel", 
    "updateArray", 
    "updateItems", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider._fillSpecification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.fillArray

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.getItemViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.updateArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, array, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.updateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getBuyCount", 
    "getCount", 
    "getSpecifications", 
    "getSpecificationsType", 
    "getTotalPriceType", 
    "getType", 
    "setBuyCount", 
    "setCount", 
    "setSpecifications", 
    "setType", 
    "totalPrice"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getBuyCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getSpecifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getSpecificationsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getTotalPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.setBuyCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.setCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.setSpecifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.totalPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.TankSetupGroupsId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "OPTIONAL_DEVICES_AND_BOOSTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider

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

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._fillBuyPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._fillBuyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, isInstalledOrMounted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._fillStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._isInstallAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.getItemsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.getUnfilteredItemsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.hasUnfitItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.array_providers.shell.chain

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.chain"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.chain"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.createShellSpecificationModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramName, parameters, mechanic)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.getMechanicParameters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanic, parameters)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.shell.getShellParameters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, shell)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.array_providers.shell - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.array_providers.shell.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.shell.chain - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.chain.from_iterable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.chain - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.chain.next (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.TankSetupGroupsId - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder - **INHERITS** -> gui.impl.wrappers.user_compound_price_model.PriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.fillArray (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.updateItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider._fillSpecification (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.updateArray (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.getItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._fillBuyStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._isInstallAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._fillBuyPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._fillStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.hasUnfitItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._mayInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.getUnfilteredItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.totalPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.setSpecifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getTotalPriceType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.setCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.setBuyCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getSpecifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getSpecificationsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getBuyCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.setType (Runtime class dictionary)