# gui.impl.lobby.tank_setup.configurations.base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.configurations.base
- **Objects:** 61
- **Updated:** 2026-12-02 11:13:26

## Objects

### gui.impl.lobby.tank_setup.configurations.base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/configurations/base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseDealPanel", 
    "BaseTankSetupTabsController", 
    "BuyPriceModelBuilder", 
    "DealPanelModel", 
    "IItemsCache", 
    "MONEY_UNDEFINED", 
    "SetupTabModel", 
    "TabsController", 
    "canBuyWithGoldExchange", 
    "dependency"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_IN_STORAGE", 
    "_MONEY", 
    "_ON_VEHICLE_IN_SETUP", 
    "_itemsCache", 
    "_updateDisabled", 
    "addItem", 
    "removeItem", 
    "updateAutoRenewalState", 
    "updateDealPanelPrice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel._updateDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prices, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel.addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel.removeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel.updateAutoRenewalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, interactor, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel.updateDealPanelPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, items, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_createViewModel", 
    "_getAllProviders", 
    "_providers", 
    "getProvider"
  ], 
  "bases": [
    "gui.impl.common.tabs_controller.TabsController"
  ]
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Entities and Components

### gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController._getAllProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController.getProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder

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

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder._createPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder.fillPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder.fillPriceModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "GENERAL", 
    "REPAIR", 
    "_initialize", 
    "getCanAccept", 
    "getCanCancel", 
    "getDealType", 
    "getDemountKitsCount", 
    "getIsAutoRenewalEnabled", 
    "getIsDisabled", 
    "getShowEliteXp", 
    "getTotalItemsInStorage", 
    "getTotalItemsInstalled", 
    "onAutoRenewalChanged", 
    "onDealCancelled", 
    "onDealConfirmed", 
    "setCanAccept", 
    "setCanCancel", 
    "setDealType", 
    "setDemountKitsCount", 
    "setIsAutoRenewalEnabled", 
    "setIsDisabled", 
    "setShowEliteXp", 
    "setTotalItemsInStorage", 
    "setTotalItemsInstalled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.price_model.PriceModel"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getCanAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getCanCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getDealType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getDemountKitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getIsAutoRenewalEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getShowEliteXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getTotalItemsInStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getTotalItemsInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setCanAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setCanCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setDealType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setDemountKitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setIsAutoRenewalEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setShowEliteXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setTotalItemsInStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setTotalItemsInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.IItemsCache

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

**Additional Topics:** Resources and Configuration, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.base.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.IItemsCache"
}

**Additional Topics:** Resources and Configuration, Vehicles, User Interface, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.base.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.IItemsCache"
}

**Additional Topics:** Resources and Configuration, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.base.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.IItemsCache"
}

**Additional Topics:** Resources and Configuration, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.base.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.IItemsCache"
}

**Additional Topics:** Resources and Configuration, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.base.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.IItemsCache"
}

**Additional Topics:** Resources and Configuration, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.base.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.IItemsCache"
}

**Additional Topics:** Resources and Configuration, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.base.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.IItemsCache"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.SetupTabModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getName", 
    "getNewItemsCount", 
    "setName", 
    "setNewItemsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.SetupTabModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.SetupTabModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.SetupTabModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.SetupTabModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.SetupTabModel.getNewItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.SetupTabModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.SetupTabModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.SetupTabModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.SetupTabModel.setNewItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.SetupTabModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.TabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_autoCreating", 
    "_createViewModel", 
    "_getTabs", 
    "_tabs", 
    "createTabModels", 
    "getDefaultTab", 
    "isVisited", 
    "setVisited", 
    "tabOrderKey", 
    "tabs", 
    "updateTabModel", 
    "updateTabModels"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.TabsController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Entities and Components

### gui.impl.lobby.tank_setup.configurations.base.TabsController._getTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.TabsController.createTabModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabsArray, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.impl.lobby.tank_setup.configurations.base.TabsController.getDefaultTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.TabsController.isVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.TabsController.setVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.TabsController.tabOrderKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.TabsController.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.base.TabsController.updateTabModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName, tabsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.impl.lobby.tank_setup.configurations.base.TabsController.updateTabModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.impl.lobby.tank_setup.configurations.base.canBuyWithGoldExchange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface, Vehicles, XML and Game Configuration

## Relationships

- gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController - **INHERITS** -> gui.impl.common.tabs_controller.TabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController.getProvider (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder - **INHERITS** -> gui.impl.wrappers.user_compound_price_model.PriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.base.TabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.TabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.TabsController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.configurations.base.TabsController.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.configurations.base.TabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.TabsController.createTabModels (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.TabsController.tabOrderKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.TabsController.setVisited (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.TabsController.updateTabModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.TabsController.updateTabModels (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.TabsController._getTabs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.TabsController.isVisited (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel.updateAutoRenewalState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel._updateDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel.removeItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel.updateDealPanelPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.configurations.base.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.base.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.configurations.base.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.configurations.base.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.configurations.base.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.configurations.base.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.configurations.base.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.configurations.base.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.SetupTabModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.base.SetupTabModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.SetupTabModel.setName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.SetupTabModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.SetupTabModel.getNewItemsCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.SetupTabModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.SetupTabModel.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.SetupTabModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.SetupTabModel.setNewItemsCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.SetupTabModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.SetupTabModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **INHERITS** -> gui.impl.gen.view_models.common.price_model.PriceModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getTotalItemsInStorage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getCanAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setCanAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setDemountKitsCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setTotalItemsInStorage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getTotalItemsInstalled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setDealType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getDemountKitsCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setCanCancel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setIsAutoRenewalEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getDealType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setShowEliteXp (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getIsAutoRenewalEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getCanCancel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setTotalItemsInstalled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getShowEliteXp (Runtime class dictionary)