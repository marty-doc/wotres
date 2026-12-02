# gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress
- **Objects:** 137
- **Updated:** 2026-12-02 11:10:50

## Objects

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CURRENCIES_CONSTANTS", 
    "GUINode", 
    "IProgressionCategoryPresenter", 
    "ModuleVehicleProgressModel", 
    "ModulesTreeViewDumper", 
    "NewModuleVehicleProgressPresenter", 
    "R", 
    "ResearchItemsData", 
    "TOOLTIPS_CONSTANTS", 
    "UnlockModuleProgressModel", 
    "UnlockVehicleProgressModel", 
    "ViewComponent", 
    "args2params", 
    "createBackportTooltipDecorator", 
    "createTooltipData", 
    "event_dispatcher", 
    "events", 
    "g_currentPreviewVehicle", 
    "getBattleResults"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.CURRENCIES_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BPBIT", 
    "BPCOIN", 
    "BPCOIN_COLOR", 
    "BPCOIN_INDEX", 
    "BRCOIN", 
    "CREDITS", 
    "CREDITS_COLOR", 
    "CREDITS_INDEX", 
    "CRYSTAL", 
    "CRYSTAL_COLOR", 
    "CRYSTAL_INDEX", 
    "EQUIP_COIN", 
    "EQUIP_COIN_COLOR", 
    "EQUIP_COIN_INDEX", 
    "ERROR", 
    "EVENT_COIN", 
    "EVENT_COIN_COLOR", 
    "EVENT_COIN_INDEX", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG_COLOR", 
    "GOLD_COLOR", 
    "GOLD_INDEX", 
    "SINGAPORE_ALTERNATIVE_CURRENCIES_SET", 
    "WDR_COIN", 
    "WDR_COIN_COLOR", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GUINode(id, state, unlockProps)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "state", 
    "unlockProps"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GUINode object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GUINode object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode.unlockProps

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getPathToResource", 
    "getViewAlias"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getUnlockedModule", 
    "getUnlockedModuleType", 
    "getUnlockedVehicles", 
    "getUnlockedVehiclesType", 
    "onNavigate", 
    "setUnlockedModule", 
    "setUnlockedVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.getUnlockedModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.getUnlockedModuleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.getUnlockedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.getUnlockedVehiclesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.setUnlockedModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.setUnlockedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModulesTreeViewDumper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getItemData", 
    "_itemsCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModulesTreeViewDumper._getItemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node, rootItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModulesTreeViewDumper"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_NewModuleVehicleProgressPresenter__createUnlockModule", 
    "_NewModuleVehicleProgressPresenter__createUnlockVehicle", 
    "_NewModuleVehicleProgressPresenter__onNavigate", 
    "_NewModuleVehicleProgressPresenter__onPremiumXpBonusChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "_updateModel", 
    "_updateProgress", 
    "createToolTip", 
    "finalize", 
    "getPathToResource", 
    "getTooltipData", 
    "getViewAlias", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, unlockProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, unlockProps, avgBattlesTillUnlock)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onPremiumXpBonusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_ResearchItemsData__fixLevel", 
    "_ResearchItemsData__fixPath", 
    "_addTopNode", 
    "_canSell", 
    "_findNext2UnlockItems", 
    "_getAnnouncementData", 
    "_getNewCost", 
    "_getNodeData", 
    "_getNodesToInvalidate", 
    "_getRootUnlocksDescrs", 
    "_itemsCache", 
    "_loadAnnouncement", 
    "_loadAutoUnlockItems", 
    "_loadItems", 
    "_loadRoot", 
    "_loadTopLevel", 
    "_mayObtainForMoney", 
    "_moduleInstaller", 
    "_needLast2BuyFlag", 
    "_rootCD", 
    "_setModuleInstaller", 
    "clear", 
    "clearRootCD", 
    "getNationID", 
    "getRootCD", 
    "getRootItem", 
    "getRootNode", 
    "getTopLevel", 
    "getTopLevelByItemCD", 
    "getUrgentIds", 
    "invalidateHovered", 
    "invalidateInstalled", 
    "invalidateItem", 
    "invalidateUnlocks", 
    "invalidateVehicleCollectorState", 
    "isInstallItemsEnabled", 
    "isRedrawNodes", 
    "load", 
    "setRootCD"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._ResearchItemsData__fixLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, path, maxPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._ResearchItemsData__fixPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._addTopNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._canSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._findNext2UnlockItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodes_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getAnnouncementData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD, path, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getNewCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, level, oldCost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getNodeData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getNodesToInvalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getRootUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadAnnouncement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadAutoUnlockItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem, unlockStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem, unlockStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem, unlockStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadTopLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem, unlockStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._mayObtainForMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._needLast2BuyFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._setModuleInstaller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.clearRootCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getNationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getRootCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getRootItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getRootNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getTopLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getTopLevelByItemCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getUrgentIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateUnlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateVehicleCollectorState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.isInstallItemsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.isRedrawNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.setRootCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getIconName", 
    "getItemTypeName", 
    "getLevel", 
    "getModuleId", 
    "getPriceType", 
    "getUserName", 
    "price", 
    "setIconName", 
    "setItemTypeName", 
    "setLevel", 
    "setModuleId", 
    "setUserName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getItemTypeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getModuleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setItemTypeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setModuleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getAvgBattlesTillUnlock", 
    "getLevel", 
    "getNationName", 
    "getPriceType", 
    "getUserName", 
    "getVehicleIcon", 
    "getVehicleId", 
    "getVehicleType", 
    "price", 
    "setAvgBattlesTillUnlock", 
    "setLevel", 
    "setNationName", 
    "setUserName", 
    "setVehicleIcon", 
    "setVehicleId", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getAvgBattlesTillUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getNationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getVehicleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getVehicleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setAvgBattlesTillUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setNationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setVehicleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setVehicleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Python API and Object Model

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.getBattleResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

## Relationships

- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.setUnlockedModule (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.setUnlockedVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.getUnlockedVehiclesType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.getUnlockedModuleType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.getUnlockedModule (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.getUnlockedVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModulesTreeViewDumper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModulesTreeViewDumper - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModulesTreeViewDumper._getItemData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setVehicleId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setVehicleIcon (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.price (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getNationName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setUserName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getAvgBattlesTillUnlock (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setAvgBattlesTillUnlock (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setNationName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getVehicleIcon (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getUserName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getVehicleId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onPremiumXpBonusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockModule (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setUserName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setIconName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.price (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getIconName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getItemTypeName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setItemTypeName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getModuleId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getUserName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setModuleId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._setModuleInstaller (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.load (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getUrgentIds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateVehicleCollectorState (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._ResearchItemsData__fixLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getNodesToInvalidate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.isRedrawNodes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadAutoUnlockItems (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.clearRootCD (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getNewCost (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadTopLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getTopLevelByItemCD (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._canSell (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateHovered (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getRootItem (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getRootCD (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._needLast2BuyFlag (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateUnlocks (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.isInstallItemsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadAnnouncement (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getNationID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getRootUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._findNext2UnlockItems (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateItem (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getNodeData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadItems (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateInstalled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getAnnouncementData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.setRootCD (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._ResearchItemsData__fixPath (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._mayObtainForMoney (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getRootNode (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getTopLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadRoot (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._addTopNode (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode._make (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode.id (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode._replace (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode.state (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode._asdict (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode.unlockProps (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.CURRENCIES_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)