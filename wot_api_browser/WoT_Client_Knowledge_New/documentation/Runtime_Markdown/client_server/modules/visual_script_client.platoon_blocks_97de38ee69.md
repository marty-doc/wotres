# visual_script_client.platoon_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/visual_script_client.platoon_blocks
- **Objects:** 90
- **Updated:** 2026-12-02 11:23:37

## Objects

### visual_script_client.platoon_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/platoon_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "IPlatoonController", 
    "Meta", 
    "OnPlatoonStateChanged", 
    "PlatoonMeta", 
    "SLOT_TYPE", 
    "absolute_import", 
    "dependency", 
    "dependencyImporter", 
    "events", 
    "shared"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Block

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### visual_script_client.platoon_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### visual_script_client.platoon_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.platoon_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.platoon_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### visual_script_client.platoon_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### visual_script_client.platoon_blocks.IPlatoonController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### visual_script_client.platoon_blocks.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Security and Validation

### visual_script_client.platoon_blocks.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### visual_script_client.platoon_blocks.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### visual_script_client.platoon_blocks.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### visual_script_client.platoon_blocks.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### visual_script_client.platoon_blocks.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### visual_script_client.platoon_blocks.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### visual_script_client.platoon_blocks.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### visual_script_client.platoon_blocks.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### visual_script_client.platoon_blocks.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking, Missions and Objectives

### visual_script_client.platoon_blocks.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.platoon_blocks.Meta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.Meta"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.platoon_blocks.OnPlatoonStateChanged

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_OnPlatoonStateChanged__enablePlatoonLighting", 
    "_OnPlatoonStateChanged__onPlatoonTankEnter", 
    "_OnPlatoonStateChanged__onPlatoonTankLeave", 
    "_OnPlatoonStateChanged__subscribe", 
    "_OnPlatoonStateChanged__unsubscribe", 
    "_PLAYER_INDEX", 
    "_platoonController"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.platoon_blocks.PlatoonMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__enablePlatoonLighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.OnPlatoonStateChanged"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__onPlatoonTankEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.OnPlatoonStateChanged"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__onPlatoonTankLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.OnPlatoonStateChanged"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.OnPlatoonStateChanged"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.OnPlatoonStateChanged"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.platoon_blocks.PlatoonMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.PlatoonMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.PlatoonMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.PlatoonMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.PlatoonMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.PlatoonMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.PlatoonMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.PlatoonMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.platoon_blocks.PlatoonMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.SLOT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.platoon_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- visual_script_client.platoon_blocks.PlatoonMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.platoon_blocks.PlatoonMeta - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.PlatoonMeta.blockCategory (Runtime class dictionary)
- visual_script_client.platoon_blocks.PlatoonMeta - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.PlatoonMeta.blockColor (Runtime class dictionary)
- visual_script_client.platoon_blocks.PlatoonMeta - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.PlatoonMeta.blockAspects (Runtime class dictionary)
- visual_script_client.platoon_blocks.PlatoonMeta - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.PlatoonMeta.blockIcon (Runtime class dictionary)
- visual_script_client.platoon_blocks - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- visual_script_client.platoon_blocks.OnPlatoonStateChanged - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.platoon_blocks.OnPlatoonStateChanged - **INHERITS** -> visual_script_client.platoon_blocks.PlatoonMeta (Runtime class __bases__)
- visual_script_client.platoon_blocks.OnPlatoonStateChanged - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__onPlatoonTankLeave (Runtime class dictionary)
- visual_script_client.platoon_blocks.OnPlatoonStateChanged - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__onPlatoonTankEnter (Runtime class dictionary)
- visual_script_client.platoon_blocks.OnPlatoonStateChanged - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__subscribe (Runtime class dictionary)
- visual_script_client.platoon_blocks.OnPlatoonStateChanged - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__unsubscribe (Runtime class dictionary)
- visual_script_client.platoon_blocks.OnPlatoonStateChanged - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__enablePlatoonLighting (Runtime class dictionary)
- visual_script_client.platoon_blocks - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- visual_script_client.platoon_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.platoon_blocks.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.platoon_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.platoon_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.platoon_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.platoon_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.platoon_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.platoon_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.platoon_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.platoon_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.platoon_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.platoon_blocks - **IMPORTS** -> gui.shared (Runtime module namespace reference)
- visual_script_client.platoon_blocks.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.isInCoolDown (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.getPrbEntity (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.isInSearch (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.getSquadManStates (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.canStartSearch (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.cancelSearch (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.createPlatoon (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.destroyUI (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.leavePlatoon (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.isInQueue (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.startSearch (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.getChannelController (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.getPopoverParams (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.setPopoverParams (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.isInPlatoon (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.getPermissions (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.getFunctionalState (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.IPlatoonController.getQueueType (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.platoon_blocks.Block - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block - **DECLARES_METHOD** -> visual_script_client.platoon_blocks.Block.captionText (Runtime class dictionary)