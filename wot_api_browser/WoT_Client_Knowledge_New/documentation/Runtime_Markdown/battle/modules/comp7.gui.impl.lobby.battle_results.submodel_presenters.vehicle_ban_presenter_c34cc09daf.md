# comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter
- **Objects:** 39
- **Updated:** 2026-12-02 10:58:15

## Objects

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/vehicle_ban_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleResultsSubPresenter", 
    "Comp7BansModel", 
    "Comp7VehicleBanSubPresenter", 
    "IItemsCache", 
    "absolute_import", 
    "dependency", 
    "fillVehicleModel", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_battleResults", 
    "addSubPresenter", 
    "createContextMenu", 
    "createToolTipContent", 
    "finalize", 
    "getBattleResults", 
    "getViewModelType", 
    "initialize", 
    "packBattleResults", 
    "removeSubPacker"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.getBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.removeSubPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "bannedByAlliesVehicle", 
    "bannedByEnemiesVehicle", 
    "getAlliesVotes", 
    "getBannedByAlliesVehicleType", 
    "getBannedByEnemiesVehicleType", 
    "getEnemyVotes", 
    "getIsAlliesRandomlySelected", 
    "getIsEnabled", 
    "getIsEnemyRandomlySelected", 
    "setAlliesVotes", 
    "setEnemyVotes", 
    "setIsAlliesRandomlySelected", 
    "setIsEnabled", 
    "setIsEnemyRandomlySelected"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.bannedByAlliesVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.bannedByEnemiesVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getAlliesVotes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getBannedByAlliesVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getBannedByEnemiesVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getEnemyVotes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getIsAlliesRandomlySelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getIsEnemyRandomlySelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setAlliesVotes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setEnemyVotes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setIsAlliesRandomlySelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setIsEnemyRandomlySelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Comp7VehicleBanSubPresenter__itemsCache", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.fillVehicleModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

## Relationships

- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.bannedByAlliesVehicle (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setIsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setIsAlliesRandomlySelected (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getBannedByAlliesVehicleType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setEnemyVotes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setAlliesVotes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getIsEnemyRandomlySelected (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getIsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getBannedByEnemiesVehicleType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getAlliesVotes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setIsEnemyRandomlySelected (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getIsAlliesRandomlySelected (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.bannedByEnemiesVehicle (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getEnemyVotes (Runtime class dictionary)