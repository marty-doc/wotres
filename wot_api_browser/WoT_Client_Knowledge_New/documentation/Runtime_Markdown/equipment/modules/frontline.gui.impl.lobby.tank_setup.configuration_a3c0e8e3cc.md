# frontline.gui.impl.lobby.tank_setup.configuration

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.impl.lobby.tank_setup.configuration
- **Objects:** 32
- **Updated:** 2026-12-02 10:59:14

## Objects

### frontline.gui.impl.lobby.tank_setup.configuration

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/configuration.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseDealPanel", 
    "BaseTankSetupTabsController", 
    "BattleAbilityProvider", 
    "EpicBattleDealPanel", 
    "EpicBattleTabs", 
    "EpicBattleTabsController", 
    "absolute_import", 
    "tabUpdateFunc"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, Vehicles, XML and Game Configuration

### frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel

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

### frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel._updateDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prices, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel.addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel.removeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel.updateAutoRenewalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, interactor, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel.updateDealPanelPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, items, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController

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

### frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Entities and Components

### frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController._getAllProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController.getProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BattleAbilityProvider__epicMetaGameCtrl", 
    "_BattleAbilityProvider__sessionProvider", 
    "_fillStatus", 
    "_getCategoryRank", 
    "_getCriteria", 
    "_getEpicSkills", 
    "_getItemTypeID", 
    "createSlot", 
    "fillArray", 
    "getItemViewModel", 
    "getItemsList", 
    "updateArray", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Logic, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._fillStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

**Additional Topics:** Resources and Configuration, Battle Logic, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._getCategoryRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

**Additional Topics:** Resources and Configuration, Battle Logic, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._getCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

**Additional Topics:** Resources and Configuration, Battle Logic, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Crew and Skills, User Interface

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

**Additional Topics:** Resources and Configuration, Battle Logic, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

**Additional Topics:** Resources and Configuration, Battle Logic, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.fillArray

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

**Additional Topics:** Resources and Configuration, Battle Logic, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.getItemViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Logic, Battle Modes and Scenarios

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.getItemsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

**Additional Topics:** Resources and Configuration, Battle Logic, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.updateArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, array, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

**Additional Topics:** Resources and Configuration, Battle Logic, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

**Additional Topics:** Resources and Configuration, Battle Logic, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleDealPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "updateDealPanelPrice"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Logic, Vehicles

### frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleDealPanel.updateDealPanelPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, items, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleDealPanel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Logic, Vehicles

### frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "BATTLE_ABILITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Logic, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getAllProviders", 
    "_updateOptDevice", 
    "getDefaultTab", 
    "tabOrderKey"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController._getAllProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController._updateOptDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController.getDefaultTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController.tabOrderKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.configuration.tabUpdateFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tabName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface, Vehicles, XML and Game Configuration

## Relationships

- frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleDealPanel - **INHERITS** -> gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleDealPanel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleDealPanel.updateDealPanelPrice (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel.updateAutoRenewalState (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel.addItem (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel._updateDisabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel.removeItem (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel.updateDealPanelPrice (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController - **INHERITS** -> gui.impl.common.tabs_controller.TabsController (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController._getAllProviders (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController._createViewModel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController.getProvider (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController - **INHERITS** -> gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController.tabOrderKey (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController._getAllProviders (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController.getDefaultTab (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController._updateOptDevice (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.getItemViewModel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._getCategoryRank (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.getItemsList (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.fillArray (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._getCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._fillStatus (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._getItemTypeID (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.updateArray (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.createSlot (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.updateSlot (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)