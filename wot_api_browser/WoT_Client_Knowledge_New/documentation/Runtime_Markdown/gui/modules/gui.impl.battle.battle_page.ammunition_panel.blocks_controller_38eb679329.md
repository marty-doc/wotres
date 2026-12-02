# gui.impl.battle.battle_page.ammunition_panel.blocks_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.battle.battle_page.ammunition_panel.blocks_controller
- **Objects:** 76
- **Updated:** 2026-12-02 11:06:06

## Objects

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/battle/battle_page/ammunition_panel/blocks_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AmmunitionBlocksController", 
    "ConsumablesBlock", 
    "ISettingsCore", 
    "PrebattleAmmunitionBlocksController", 
    "PrebattleShellAmmunitionSlot", 
    "PrebattleShellsBlock", 
    "RespawnAmmunitionBlocksController", 
    "RespawnConsumablesBlock", 
    "RespawnShellsBlock", 
    "ShellBattleState", 
    "ShellsBlock", 
    "TYPE_CHECKING", 
    "TankSetupConstants", 
    "_EMPTY_INT_COMPACT_DESCRIPTOR", 
    "absolute_import", 
    "dependency", 
    "tabUpdateFunc"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_createViewModel", 
    "_updateBattleAbilities", 
    "_updateBattleBoosters", 
    "_updateConsumables", 
    "_updateOptDevices", 
    "_updateShells"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleAbilities

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleBoosters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateConsumables

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateOptDevices

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateShells

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateOverlayAspects", 
    "_updateSlotWithItem", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getSectionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._updateOverlayAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotModel, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock.createBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_PrebattleAmmunitionBlocksController__currentShellIntCD", 
    "_PrebattleAmmunitionBlocksController__nextShellIntCD", 
    "_PrebattleAmmunitionBlocksController__settingsCore", 
    "_updateShells", 
    "onCurrentShellChanged", 
    "onNextShellChanged"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController._updateShells

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController.onCurrentShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController.onNextShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getShellState", 
    "setShellState"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.shell_ammunition_slot.ShellAmmunitionSlot"
  ]
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot.getShellState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot.setShellState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PrebattleShellsBlock__getShellState", 
    "_getAmmunitionSlotModel", 
    "_updateSlotWithItem"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock"
  ]
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock._PrebattleShellsBlock__getShellState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock._getAmmunitionSlotModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_updateConsumables", 
    "_updateShells"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController._updateConsumables

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController._updateShells

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnConsumablesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getKeySettings"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnConsumablesBlock._getKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnShellsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getKeySettings"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock"
  ]
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnShellsBlock._getKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellBattleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CURRENT", 
    "NEXT", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellBattleState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellBattleState"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ShellsBlock__isAmmoNotFull", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateSlotWithItem", 
    "createBlock", 
    "updateBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._ShellsBlock__isAmmoNotFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getAmmunitionSlotModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getSectionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock.createBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock.updateBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.TankSetupConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.TankSetupConstants"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller._EMPTY_INT_COMPACT_DESCRIPTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Python API and Object Model

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.tabUpdateFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tabName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

## Relationships

- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot - **INHERITS** -> gui.impl.gen.view_models.views.lobby.tank_setup.common.shell_ammunition_slot.ShellAmmunitionSlot (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot.setShellState (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot.getShellState (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnConsumablesBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnConsumablesBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnConsumablesBlock._getKeySettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnShellsBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnShellsBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnShellsBlock._getKeySettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock._PrebattleShellsBlock__getShellState (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._createViewModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateOptDevices (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleBoosters (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleAbilities (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateConsumables (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getInstalled (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getSectionName (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getKeySettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._updateOverlayAspects (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock.createBlock (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getLayout (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getInstalled (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getSectionName (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock.updateBlock (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getKeySettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._ShellsBlock__isAmmoNotFull (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock.createBlock (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getLayout (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController._updateConsumables (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController.onNextShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController.onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.init (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.options (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellBattleState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellBattleState - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellBattleState._member_type_ (Runtime class dictionary)