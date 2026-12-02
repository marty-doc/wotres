# fun_random.gui.prb_control.entities.squad.scheduler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.prb_control.entities.squad.scheduler
- **Objects:** 74
- **Updated:** 2026-12-02 10:59:51

## Objects

### fun_random.gui.prb_control.entities.squad.scheduler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/scheduler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FunRandomScheduler", 
    "FunRandomSquadScheduler", 
    "IPlatoonController", 
    "R", 
    "SystemMessages", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_playerEvents", 
    "hasSpecifiedSubMode"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_FunRandomScheduler__getDesiredSubModeID", 
    "_FunRandomScheduler__getSubModeName", 
    "_FunRandomScheduler__onDesiredSubSelection", 
    "_FunRandomScheduler__onDesiredSubUpdate", 
    "_checkEventEnding", 
    "_getController", 
    "_getMessageParams", 
    "_getResRoot", 
    "_hasConfiguredNotification", 
    "_isEventEnded", 
    "_startListening", 
    "_stopListening"
  ], 
  "bases": [
    "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._FunRandomScheduler__getDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._FunRandomScheduler__getSubModeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._FunRandomScheduler__onDesiredSubSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._FunRandomScheduler__onDesiredSubUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._checkEventEnding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._getMessageParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._getResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._hasConfiguredNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._isEventEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_FUN_RES_ROOT", 
    "_FunRandomSquadScheduler__checkLeave", 
    "_FunRandomSquadScheduler__platoonCtrl", 
    "_checkControllerLeave", 
    "_doLeave", 
    "_startListening", 
    "_stopListening", 
    "notifySubModeSwitching"
  ], 
  "bases": [
    "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler._FUN_RES_ROOT

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler"
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler._FunRandomSquadScheduler__checkLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler._checkControllerLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler._startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler._stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler.notifySubModeSwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Security and Validation

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** User Interface, Entities and Components, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### fun_random.gui.prb_control.entities.squad.scheduler.hasSpecifiedSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Timers and Scheduling

## Relationships

- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler - **INHERITS** -> fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler._startListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler._FunRandomSquadScheduler__checkLeave (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler._doLeave (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler.notifySubModeSwitching (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler._checkControllerLeave (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler._stopListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomSquadScheduler._FUN_RES_ROOT (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.prb_control.entities.squad.scheduler - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.prb_control.entities.squad.scheduler - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- fun_random.gui.prb_control.entities.squad.scheduler - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler - **INHERITS** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._FunRandomScheduler__onDesiredSubUpdate (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._startListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._FunRandomScheduler__getDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._FunRandomScheduler__onDesiredSubSelection (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._FunRandomScheduler__getSubModeName (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._getController (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._isEventEnded (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._stopListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._getResRoot (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._checkEventEnding (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._getMessageParams (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.FunRandomScheduler._hasConfiguredNotification (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isInCoolDown (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getPrbEntity (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isInSearch (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getSquadManStates (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.canStartSearch (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.cancelSearch (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.createPlatoon (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.destroyUI (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.leavePlatoon (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isInQueue (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.startSearch (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getChannelController (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getPopoverParams (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.setPopoverParams (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.isInPlatoon (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getPermissions (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getFunctionalState (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.scheduler.IPlatoonController.getQueueType (Runtime class dictionary)