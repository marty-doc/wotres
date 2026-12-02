# gui.impl.lobby.tank_setup.tank_setup_sounds

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.tank_setup_sounds
- **Objects:** 60
- **Updated:** 2026-12-02 11:13:37

## Objects

### gui.impl.lobby.tank_setup.tank_setup_sounds

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/tank_setup_sounds.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ActionSoundHelper", 
    "BaseSetupModel", 
    "BattleBoostersActionSoundHelper", 
    "CONST_CONTAINER", 
    "ConsumableActionSoundHelper", 
    "IItemsCache", 
    "OptDeviceActionSound", 
    "SoundGroups", 
    "TankSetupConstants", 
    "TankSetupSoundEvents", 
    "WWISE", 
    "dependency", 
    "first", 
    "playEnterTankSetupView", 
    "playExitTankSetupView", 
    "playOptDeviceSlotEnter", 
    "playSectionSelectSound", 
    "playSlotActionSound", 
    "playSound"
  ]
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_itemsCache", 
    "playActionSound", 
    "playDemountSound", 
    "playDestroySound", 
    "playDragAndDropSound", 
    "playRevertSound", 
    "playSelectSound", 
    "playSwapSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playActionSound

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playDemountSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playDestroySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playDragAndDropSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, leftIntCD, rightIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playRevertSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playSelectSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playSwapSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, leftIntCD, rightIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "ADD_ONE_SLOT_ACTION", 
    "DECONSTRUCT_SLOT_ACTION", 
    "DEMOUNT_SLOT_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUPS_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUP_ACTION", 
    "DESTROY_SLOT_ACTION", 
    "DRAG_AND_DROP_SLOT_ACTION", 
    "RETURN_TO_STORAGE_ACTION", 
    "REVERT_SLOT_ACTION", 
    "SELECT_SLOT_ACTION", 
    "SHOW_INFO_SLOT_ACTION", 
    "SWAP_SLOTS_ACTION", 
    "UPGRADE_SLOT_ACTION", 
    "_initialize", 
    "dealPanel", 
    "filter", 
    "getDealPanelType", 
    "getFilterType", 
    "getSlots", 
    "getSlotsType", 
    "getSyncInitiator", 
    "getTabsType", 
    "onAutoRenewalChanged", 
    "onDealCancelled", 
    "onDealConfirmed", 
    "onFilterChanged", 
    "onFilterReset", 
    "onSlotAction", 
    "onTabChanged", 
    "setSlots", 
    "setSyncInitiator", 
    "tabs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Client-Server Communication, User Interface

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Client-Server Communication, User Interface

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_CREW_BOOSTER_SOUND", 
    "_playCrewBoosterSelectSound", 
    "_playOptDeviceBoosterSelectSound", 
    "playRevertSound", 
    "playSelectSound"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper._playCrewBoosterSelectSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper._playOptDeviceBoosterSelectSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper.playRevertSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper.playSelectSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "playRevertSound", 
    "playSelectSound"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
  ]
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper.playRevertSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper.playSelectSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache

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

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache"
}

**Additional Topics:** Vehicles, Sound and Audio, User Interface

### gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_isCategoryMatch", 
    "playDragAndDropSound", 
    "playSelectSound", 
    "playSwapSound"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
  ]
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound._isCategoryMatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound.playDragAndDropSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, leftIntCD, rightIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound.playSelectSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound.playSwapSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, leftIntCD, rightIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.TankSetupConstants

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

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.TankSetupConstants"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.TankSetupSoundEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ACCEPT", 
    "AMMO_SINGLE_MINUS", 
    "AMMO_SINGLE_PLUS", 
    "CONSUMABLES_DEMOUNT", 
    "CONSUMABLES_MOUNT", 
    "EQUIPMENT_BONUS", 
    "EQUIPMENT_DEMOUNT", 
    "EQUIPMENT_DEMOUNT_KIT", 
    "EQUIPMENT_DESTROY", 
    "EQUIPMENT_MOUNT", 
    "EQUIPMENT_SLOT_PREFIX", 
    "EQUIPMENT_SWAP", 
    "INSTRUCTIONS_DEMOUNT", 
    "INSTRUCTIONS_EQUIP_NOT_SUITABLE", 
    "INSTRUCTIONS_MOUNT", 
    "RTPC_SHELLS_PROGRESS_BAR", 
    "SELECT_VIEW", 
    "STATE_PLACE", 
    "STATE_PLACE_ENTER", 
    "STATE_PLACE_GARAGE", 
    "VIEW_ENTER", 
    "VIEW_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.playEnterTankSetupView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Sound and Audio, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.playExitTankSetupView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Sound and Audio, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.playOptDeviceSlotEnter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, slotID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.playSectionSelectSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.playSlotActionSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setupName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_sounds.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound - **INHERITS** -> gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound.playSwapSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound.playSelectSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound._isCategoryMatch (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound.playDragAndDropSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper - **INHERITS** -> gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper.playSelectSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper.playRevertSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper._playCrewBoosterSelectSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper._playOptDeviceBoosterSelectSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playSelectSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playSwapSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playActionSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playDemountSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playDestroySound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playRevertSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playDragAndDropSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.tank_setup_sounds.TankSetupSoundEvents - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper - **INHERITS** -> gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper.playSelectSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper.playRevertSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.tank_setup_sounds - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getSlots (Runtime class dictionary)