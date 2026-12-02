# fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher
- **Objects:** 47
- **Updated:** 2026-12-02 10:59:51

## Objects

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/prb_control/entities/pre_queue/vehicles_watcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE_MODE_VEH_TAGS_EXCEPT_FUN", 
    "FunRandomVehiclesWatcher", 
    "FunSubModesWatcher", 
    "IItemsCache", 
    "LimitedLevelVehiclesWatcher", 
    "RestrictedVehiclesWatcher", 
    "absolute_import", 
    "chain", 
    "dependency", 
    "hasDesiredSubMode"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_FunRandomVehiclesWatcher__itemsCache", 
    "_getAllowedVehicleTypes", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getAllowedVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getForbiddenVehicleClasses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getForbiddenVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getValidLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_LimitedLevelVehiclesWatcher__itemsCache", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getValidLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_RestrictedVehiclesWatcher__itemsCache", 
    "_getAllowedVehicleTypes", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getAllowedVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleClasses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.chain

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.chain"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.chain"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.hasDesiredSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

## Relationships

- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.chain - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.chain.from_iterable (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.chain - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.chain.next (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher.stop (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getValidLevels (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher.stop (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.waitForSync (Runtime property descriptor)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.items (Runtime property descriptor)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.update (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.fini (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.init (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.onDisconnected (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher.stop (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher.start (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getValidLevels (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)