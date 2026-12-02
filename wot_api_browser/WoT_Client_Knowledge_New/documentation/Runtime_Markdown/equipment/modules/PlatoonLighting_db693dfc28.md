# PlatoonLighting

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/PlatoonLighting
- **Objects:** 83
- **Updated:** 2026-12-02 10:57:01

## Objects

### PlatoonLighting

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/PlatoonLighting.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "ClientSelectableObject", 
    "EVENT_BUS_SCOPE", 
    "Enum", 
    "IPlatoonController", 
    "Math", 
    "PlatoonLighting", 
    "_PlatoonLightingStateMachineStates", 
    "_PlatoonLightingStateMachineTriggers", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "logging", 
    "makeCallbackWeak"
  ]
}

**Additional Topics:** Graphics and Rendering

### PlatoonLighting.ClientSelectableObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_addEdgeDetect", 
    "_delEdgeDetect", 
    "_getCollisionModelsPrereqs", 
    "_getModelHeight", 
    "enabled", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onMouseDown", 
    "onMouseUp", 
    "prerequisites", 
    "setEnable", 
    "setHighlight"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "hangar_selectable_objects.interfaces.ISelectableObject"
  ]
}

**Additional Topics:** Client-Server Communication, Graphics and Rendering

### PlatoonLighting.ClientSelectableObject._addEdgeDetect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, Graphics and Rendering

### PlatoonLighting.ClientSelectableObject._delEdgeDetect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, Graphics and Rendering

### PlatoonLighting.ClientSelectableObject._getCollisionModelsPrereqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.ClientSelectableObject"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Graphics and Rendering

### PlatoonLighting.ClientSelectableObject._getModelHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.ClientSelectableObject"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Graphics and Rendering

### PlatoonLighting.ClientSelectableObject.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonLighting.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Graphics and Rendering

### PlatoonLighting.ClientSelectableObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Graphics and Rendering

### PlatoonLighting.ClientSelectableObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Graphics and Rendering

### PlatoonLighting.ClientSelectableObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Controls and Input, Graphics and Rendering

### PlatoonLighting.ClientSelectableObject.onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Controls and Input, Graphics and Rendering

### PlatoonLighting.ClientSelectableObject.onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Controls and Input, Graphics and Rendering

### PlatoonLighting.ClientSelectableObject.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Graphics and Rendering

### PlatoonLighting.ClientSelectableObject.setEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Graphics and Rendering

### PlatoonLighting.ClientSelectableObject.setHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Graphics and Rendering

### PlatoonLighting.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Graphics and Rendering

### PlatoonLighting.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Graphics and Rendering

### PlatoonLighting.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.Enum"
}

**Additional Topics:** Graphics and Rendering

### PlatoonLighting.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.Enum"
}

**Additional Topics:** Graphics and Rendering

### PlatoonLighting.IPlatoonController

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

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering, Vehicles

### PlatoonLighting.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Graphics and Rendering, Security and Validation

### PlatoonLighting.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Graphics and Rendering

### PlatoonLighting.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Graphics and Rendering

### PlatoonLighting.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Matchmaker and Matchmaking, Graphics and Rendering

### PlatoonLighting.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering, Vehicles

### PlatoonLighting.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering

### PlatoonLighting.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Matchmaker and Matchmaking, Graphics and Rendering

### PlatoonLighting.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering, Vehicles

### PlatoonLighting.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering, Store and Purchases

### PlatoonLighting.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Graphics and Rendering

### PlatoonLighting.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering, Vehicles

### PlatoonLighting.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Matchmaker and Matchmaking, Missions and Objectives

### PlatoonLighting.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.IPlatoonController"
}

**Additional Topics:** Entities and Components, Graphics and Rendering

### PlatoonLighting.PlatoonLighting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_PlatoonLighting__enablePlatoonLighting", 
    "_PlatoonLighting__enterPlatoon", 
    "_PlatoonLighting__leavePlatoon", 
    "_PlatoonLighting__onAnimatorLoaded", 
    "_PlatoonLighting__onPlatoonTankEnter", 
    "_PlatoonLighting__onPlatoonTankLeave", 
    "_PlatoonLighting__platoonController", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

**Additional Topics:** Graphics and Rendering

### PlatoonLighting.PlatoonLighting._PlatoonLighting__enablePlatoonLighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.PlatoonLighting"
}

**Additional Topics:** Graphics and Rendering

### PlatoonLighting.PlatoonLighting._PlatoonLighting__enterPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.PlatoonLighting"
}

**Additional Topics:** Graphics and Rendering

### PlatoonLighting.PlatoonLighting._PlatoonLighting__leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.PlatoonLighting"
}

**Additional Topics:** Graphics and Rendering

### PlatoonLighting.PlatoonLighting._PlatoonLighting__onAnimatorLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.PlatoonLighting"
}

**Additional Topics:** Animation, Graphics and Rendering

### PlatoonLighting.PlatoonLighting._PlatoonLighting__onPlatoonTankEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.PlatoonLighting"
}

**Additional Topics:** Graphics and Rendering, Vehicles

### PlatoonLighting.PlatoonLighting._PlatoonLighting__onPlatoonTankLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.PlatoonLighting"
}

**Additional Topics:** Graphics and Rendering, Vehicles

### PlatoonLighting.PlatoonLighting.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.PlatoonLighting"
}

**Additional Topics:** Graphics and Rendering

### PlatoonLighting.PlatoonLighting.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting.PlatoonLighting"
}

**Additional Topics:** Graphics and Rendering

### PlatoonLighting._PlatoonLightingStateMachineStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FULL_PLATOON", 
    "LEFT_TANK_READY", 
    "PLAYER_ORIGINAL_LIGHTING", 
    "PLAYER_PLATOON_LIGHTING", 
    "RIGHT_TANK_READY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Graphics and Rendering

### PlatoonLighting._PlatoonLightingStateMachineStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting._PlatoonLightingStateMachineStates"
}

**Additional Topics:** Graphics and Rendering

### PlatoonLighting._PlatoonLightingStateMachineTriggers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "PLATOON_LEFT_ENTER", 
    "PLATOON_LEFT_EXIT", 
    "PLATOON_PLAYER_ENTER", 
    "PLATOON_PLAYER_EXIT", 
    "PLATOON_RIGHT_ENTER", 
    "PLATOON_RIGHT_EXIT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Graphics and Rendering

### PlatoonLighting._PlatoonLightingStateMachineTriggers._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonLighting._PlatoonLightingStateMachineTriggers"
}

**Additional Topics:** Graphics and Rendering

### PlatoonLighting._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics, Graphics and Rendering

### PlatoonLighting.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Graphics and Rendering

## Relationships

- PlatoonLighting._PlatoonLightingStateMachineTriggers - **INHERITS** -> enum.Enum (Runtime class __bases__)
- PlatoonLighting._PlatoonLightingStateMachineTriggers - **DECLARES_METHOD** -> PlatoonLighting._PlatoonLightingStateMachineTriggers._member_type_ (Runtime class dictionary)
- PlatoonLighting - **IMPORTS** -> logging (Runtime module namespace reference)
- PlatoonLighting.ClientSelectableObject - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- PlatoonLighting.ClientSelectableObject - **INHERITS** -> hangar_selectable_objects.interfaces.ISelectableObject (Runtime class __bases__)
- PlatoonLighting.ClientSelectableObject - **DECLARES_METHOD** -> PlatoonLighting.ClientSelectableObject.onMouseClick (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject - **DECLARES_METHOD** -> PlatoonLighting.ClientSelectableObject.setHighlight (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject - **DECLARES_METHOD** -> PlatoonLighting.ClientSelectableObject.prerequisites (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject - **DECLARES_METHOD** -> PlatoonLighting.ClientSelectableObject.onEnterWorld (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject - **DECLARES_METHOD** -> PlatoonLighting.ClientSelectableObject._delEdgeDetect (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject - **DECLARES_METHOD** -> PlatoonLighting.ClientSelectableObject.setEnable (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject - **DECLARES_METHOD** -> PlatoonLighting.ClientSelectableObject.onMouseDown (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject - **DECLARES_METHOD** -> PlatoonLighting.ClientSelectableObject.onLeaveWorld (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject - **DECLARES_METHOD** -> PlatoonLighting.ClientSelectableObject.onMouseUp (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject - **DECLARES_METHOD** -> PlatoonLighting.ClientSelectableObject._getCollisionModelsPrereqs (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject - **DECLARES_METHOD** -> PlatoonLighting.ClientSelectableObject._getModelHeight (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject - **DECLARES_METHOD** -> PlatoonLighting.ClientSelectableObject._addEdgeDetect (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject - **DECLARES_PROPERTY** -> PlatoonLighting.ClientSelectableObject.enabled (Runtime property descriptor)
- PlatoonLighting.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PlatoonLighting.Enum - **DECLARES_METHOD** -> PlatoonLighting.Enum._member_type_ (Runtime class dictionary)
- PlatoonLighting.Enum - **DECLARES_METHOD** -> PlatoonLighting.Enum._convert (Runtime class dictionary)
- PlatoonLighting - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- PlatoonLighting - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- PlatoonLighting._PlatoonLightingStateMachineStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- PlatoonLighting._PlatoonLightingStateMachineStates - **DECLARES_METHOD** -> PlatoonLighting._PlatoonLightingStateMachineStates._member_type_ (Runtime class dictionary)
- PlatoonLighting - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- PlatoonLighting - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- PlatoonLighting - **IMPORTS** -> Math (Runtime module namespace reference)
- PlatoonLighting.PlatoonLighting - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- PlatoonLighting.PlatoonLighting - **DECLARES_METHOD** -> PlatoonLighting.PlatoonLighting._PlatoonLighting__onAnimatorLoaded (Runtime class dictionary)
- PlatoonLighting.PlatoonLighting - **DECLARES_METHOD** -> PlatoonLighting.PlatoonLighting.onEnterWorld (Runtime class dictionary)
- PlatoonLighting.PlatoonLighting - **DECLARES_METHOD** -> PlatoonLighting.PlatoonLighting._PlatoonLighting__onPlatoonTankLeave (Runtime class dictionary)
- PlatoonLighting.PlatoonLighting - **DECLARES_METHOD** -> PlatoonLighting.PlatoonLighting._PlatoonLighting__enablePlatoonLighting (Runtime class dictionary)
- PlatoonLighting.PlatoonLighting - **DECLARES_METHOD** -> PlatoonLighting.PlatoonLighting.onLeaveWorld (Runtime class dictionary)
- PlatoonLighting.PlatoonLighting - **DECLARES_METHOD** -> PlatoonLighting.PlatoonLighting._PlatoonLighting__leavePlatoon (Runtime class dictionary)
- PlatoonLighting.PlatoonLighting - **DECLARES_METHOD** -> PlatoonLighting.PlatoonLighting._PlatoonLighting__enterPlatoon (Runtime class dictionary)
- PlatoonLighting.PlatoonLighting - **DECLARES_METHOD** -> PlatoonLighting.PlatoonLighting._PlatoonLighting__onPlatoonTankEnter (Runtime class dictionary)
- PlatoonLighting - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- PlatoonLighting.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.isInCoolDown (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.getPrbEntity (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.isInSearch (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.getSquadManStates (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.canStartSearch (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.cancelSearch (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.createPlatoon (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.destroyUI (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.leavePlatoon (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.isInQueue (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.startSearch (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.getChannelController (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.getPopoverParams (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.setPopoverParams (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.isInPlatoon (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.getPermissions (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.getFunctionalState (Runtime class dictionary)
- PlatoonLighting.IPlatoonController - **DECLARES_METHOD** -> PlatoonLighting.IPlatoonController.getQueueType (Runtime class dictionary)
- PlatoonLighting.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)