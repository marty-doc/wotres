# gui.impl.lobby.tank_setup.configurations.shell

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.configurations.shell
- **Objects:** 27
- **Updated:** 2026-12-02 11:13:27

## Objects

### gui.impl.lobby.tank_setup.configurations.shell

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/configurations/shell.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseDealPanel", 
    "BaseTankSetupTabsController", 
    "ShellDealPanel", 
    "ShellProvider", 
    "ShellTabs", 
    "ShellTabsController", 
    "tabUpdateFunc"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel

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

**Additional Topics:** User Interface, Resources and Configuration, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel._updateDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prices, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel"
}

**Additional Topics:** User Interface, Resources and Configuration, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel.addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel"
}

**Additional Topics:** User Interface, Resources and Configuration, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel.removeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel"
}

**Additional Topics:** User Interface, Resources and Configuration, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel.updateAutoRenewalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, interactor, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel"
}

**Additional Topics:** User Interface, Resources and Configuration, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel.updateDealPanelPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, items, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel"
}

**Additional Topics:** User Interface, Resources and Configuration, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController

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

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Entities and Components

### gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController._getAllProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController.getProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.configurations.shell.ShellDealPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "addItem"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.configurations.shell.ShellDealPanel.addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellDealPanel"
}

**Additional Topics:** User Interface, Resources and Configuration, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.configurations.shell.ShellProvider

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

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.shell.ShellProvider._fillSpecification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.fillArray

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.getItemViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellProvider"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.updateArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, array, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.updateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.shell.ShellTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getAllProviders", 
    "_updateDefault", 
    "getDefaultTab"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
  ]
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController._getAllProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController._updateDefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController.getDefaultTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.configurations.shell.tabUpdateFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tabName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController - **INHERITS** -> gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController._updateDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellDealPanel - **INHERITS** -> gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.shell.ShellDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.ShellDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.shell.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.fillArray (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.updateItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.ShellProvider._fillSpecification (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.updateArray (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel.updateAutoRenewalState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel._updateDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel.removeItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel.updateDealPanelPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController - **INHERITS** -> gui.impl.common.tabs_controller.TabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController.getProvider (Runtime class dictionary)