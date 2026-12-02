# gui.impl.lobby.tank_setup.configurations.battle_booster

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.configurations.battle_booster
- **Objects:** 20
- **Updated:** 2026-12-02 11:13:26

## Objects

### gui.impl.lobby.tank_setup.configurations.battle_booster

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/configurations/battle_booster.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BaseTankSetupTabsController", 
    "BattleBoosterTabs", 
    "BattleBoostersTabsController", 
    "CrewBattleBoosterProvider", 
    "OptDeviceBattleBoosterProvider", 
    "tabUpdateFunc"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController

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

**Additional Topics:** Resources and Configuration, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Logic, Battle Modes and Scenarios

### gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController._getAllProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController.getProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoosterTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CREW", 
    "OPT_DEVICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getAllProviders", 
    "_updateCrew", 
    "_updateOptDevice", 
    "getDefaultTab", 
    "tabOrderKey"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
  ]
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController._getAllProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController._updateCrew

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController._updateOptDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController"
}

### gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController.getDefaultTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController.tabOrderKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_fillDescription", 
    "_fillHighlights", 
    "_getItemCriteria"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
  ]
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider._fillDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider._fillHighlights

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_fillDescription", 
    "_getItemCriteria"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
  ]
}

### gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider._fillDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider"
}

### gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider"
}

### gui.impl.lobby.tank_setup.configurations.battle_booster.tabUpdateFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tabName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Battle Logic, User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider._fillDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider._fillHighlights (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider._fillDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoosterTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController - **INHERITS** -> gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController.tabOrderKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController._updateOptDevice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController._updateCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController - **INHERITS** -> gui.impl.common.tabs_controller.TabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController.getProvider (Runtime class dictionary)