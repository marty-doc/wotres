# gui.impl.lobby.tank_setup.configurations.consumable

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.configurations.consumable
- **Objects:** 22
- **Updated:** 2026-12-02 11:13:26

## Objects

### gui.impl.lobby.tank_setup.configurations.consumable

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/configurations/consumable.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseTankSetupTabsController", 
    "ConsumableDeviceProvider", 
    "ConsumableTabs", 
    "ConsumableTabsController", 
    "tabUpdateFunc"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.consumable.BaseTankSetupTabsController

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

### gui.impl.lobby.tank_setup.configurations.consumable.BaseTankSetupTabsController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.consumable.BaseTankSetupTabsController"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Entities and Components

### gui.impl.lobby.tank_setup.configurations.consumable.BaseTankSetupTabsController._getAllProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.consumable.BaseTankSetupTabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.consumable.BaseTankSetupTabsController.getProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.consumable.BaseTankSetupTabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ConsumableDeviceProvider__fillDescription", 
    "_fillHighlights", 
    "_getEquipment", 
    "_getItemCriteria", 
    "_getItemTypeID", 
    "_mayInstall", 
    "createSlot", 
    "getItemViewModel", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider._ConsumableDeviceProvider__fillDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider._fillHighlights

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider._getEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider._mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider.getItemViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "DEFAULT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getAllProviders", 
    "_updateDefault", 
    "getDefaultTab", 
    "tabOrderKey"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
  ]
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController._getAllProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController._updateDefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController.getDefaultTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController.tabOrderKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.consumable.tabUpdateFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tabName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface, Vehicles, XML and Game Configuration

## Relationships

- gui.impl.lobby.tank_setup.configurations.consumable.BaseTankSetupTabsController - **INHERITS** -> gui.impl.common.tabs_controller.TabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.consumable.BaseTankSetupTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.consumable.BaseTankSetupTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.consumable.BaseTankSetupTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.consumable.BaseTankSetupTabsController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.consumable.BaseTankSetupTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.consumable.BaseTankSetupTabsController.getProvider (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController - **INHERITS** -> gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController.tabOrderKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController._updateDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.consumable.ConsumableTabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider._getEquipment (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider._fillHighlights (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider._mayInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider._getItemTypeID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider._ConsumableDeviceProvider__fillDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.consumable.ConsumableDeviceProvider.updateSlot (Runtime class dictionary)