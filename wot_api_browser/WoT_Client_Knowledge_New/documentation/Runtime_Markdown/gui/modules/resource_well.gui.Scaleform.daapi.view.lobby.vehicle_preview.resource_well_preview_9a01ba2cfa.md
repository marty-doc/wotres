# resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview
- **Objects:** 112
- **Updated:** 2026-12-02 11:22:35

## Objects

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/resource_well_preview.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "IHangarSpace", 
    "IResourceWellController", 
    "RESOURCE_WELL_PREVIEW_SOUND_SPACE", 
    "ResourceWellVehiclePreview", 
    "SOUNDS", 
    "TabID", 
    "VEHPREVIEW_CONSTANTS", 
    "VehiclePreview", 
    "absolute_import", 
    "dependency", 
    "events"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.EVENT_BUS_SCOPE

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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

**Additional Topics:** Entities and Components

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

**Additional Topics:** Entities and Components

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

**Additional Topics:** Vehicles

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

**Additional Topics:** Camera and View

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "config", 
    "getAvailableRewards", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getPurchaseMode", 
    "getReceivedRewardIDs", 
    "getRewardLeftCount", 
    "getRewardLimit", 
    "getRewardSequence", 
    "getRewardStyleID", 
    "getRewardVehicle", 
    "isActive", 
    "isEnabled", 
    "isFinished", 
    "isForbiddenAccount", 
    "isNotStarted", 
    "isParentRewardAvailable", 
    "isPaused", 
    "isRewardAvailable", 
    "isRewardCountAvailable", 
    "isRewardReceived", 
    "isRewardVehicle", 
    "isRewardsOver", 
    "isSeasonNumberDefault", 
    "isStarted", 
    "onEventUpdated", 
    "onNumberRequesterUpdated", 
    "onSettingsChanged", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

**Additional Topics:** Resources and Configuration

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getAvailableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getPurchaseMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getReceivedRewardIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isForbiddenAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isNotStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isParentRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardCountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isSeasonNumberDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.startNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.stopNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.RESOURCE_WELL_PREVIEW_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ResourceWellVehiclePreview__hangarSpace", 
    "_ResourceWellVehiclePreview__onEventStateUpdated", 
    "_ResourceWellVehiclePreview__onViewClosed", 
    "_ResourceWellVehiclePreview__onViewOpened", 
    "_ResourceWellVehiclePreview__resourceWell", 
    "_dispose", 
    "_getExitEvent", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_processBackClick", 
    "setBottomPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._ResourceWellVehiclePreview__onEventStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._ResourceWellVehiclePreview__onViewClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._ResourceWellVehiclePreview__onViewOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._getExitEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._processBackClick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview.setBottomPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.SOUNDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMMON_ENTER", 
    "COMMON_EXIT", 
    "PREVIEW_ENTER", 
    "PREVIEW_EXIT", 
    "PREVIEW_SPACE", 
    "SPACE", 
    "STATE_PLACE", 
    "STATE_PLACE_GARAGE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.TabID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BASE_VEHICLE", 
    "NONE", 
    "PERSONAL_NUMBER_VEHICLE", 
    "STYLE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.TabID._member_type_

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
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.TabID"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VEHPREVIEW_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_VehiclePreview__comparisonBasket", 
    "_VehiclePreview__fullUpdate", 
    "_VehiclePreview__getInfoPanelListDescription", 
    "_VehiclePreview__guiLoader", 
    "_VehiclePreview__handleWindowClose", 
    "_VehiclePreview__heroTanksControl", 
    "_VehiclePreview__onCompareBasketChanged", 
    "_VehiclePreview__onHangarCreateOrRefresh", 
    "_VehiclePreview__onOfferChanged", 
    "_VehiclePreview__onVehicleChanged", 
    "_VehiclePreview__onVehicleLoading", 
    "_VehiclePreview__onViewLoaded", 
    "_VehiclePreview__prepareItems", 
    "_VehiclePreview__settingsCore", 
    "_VehiclePreview__updateCrewTabLabel", 
    "_VehiclePreview__updateHeaderData", 
    "_VehiclePreview__updateModuleBullet", 
    "_VehiclePreview__updateTabsData", 
    "_createSelectableLogic", 
    "_dispose", 
    "_fade3DEntityAndHideTT", 
    "_getData", 
    "_getPrbEntityType", 
    "_hangarSpace", 
    "_highlight3DEntityAndShowTT", 
    "_itemsCache", 
    "_onInventoryChanged", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_processBackClick", 
    "_resetPostProgressionBullet", 
    "closeView", 
    "handleSelectedEntityUpdated", 
    "onBackClick", 
    "onCompareClick", 
    "onGoToPostProgressionClick", 
    "onOpenInfoTab", 
    "setBottomPanel", 
    "setTopPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView", 
    "gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__fullUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__handleWindowClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

**Additional Topics:** Hangar and Garage

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onOfferChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onVehicleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctxEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__prepareItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__updateHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__updateModuleBullet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__updateTabsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._createSelectableLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._fade3DEntityAndHideTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._highlight3DEntityAndShowTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._onInventoryChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._processBackClick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._resetPostProgressionBullet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.handleSelectedEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.onBackClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.onCompareClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.onGoToPostProgressionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.onOpenInfoTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.setBottomPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.setTopPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview"
}

## Relationships

- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **INHERITS** -> gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._onInventoryChanged (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._highlight3DEntityAndShowTT (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._populate (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._processBackClick (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._createSelectableLogic (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onVehicleLoading (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._onRegisterFlashComponent (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__fullUpdate (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.onCompareClick (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__updateModuleBullet (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._fade3DEntityAndHideTT (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onViewLoaded (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.onGoToPostProgressionClick (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.handleSelectedEntityUpdated (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.closeView (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__handleWindowClose (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__updateHeaderData (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._dispose (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._getPrbEntityType (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onOfferChanged (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._resetPostProgressionBullet (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__updateTabsData (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._getData (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.setBottomPanel (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.onBackClick (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onVehicleChanged (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.onOpenInfoTab (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.setTopPanel (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__prepareItems (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.TabID - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.TabID - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.TabID._member_type_ (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.getAnchorParams (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_PROPERTY** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.isModelLoaded (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.removeVehicle (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_PROPERTY** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.visibilityMask (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_PROPERTY** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.space (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.init (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.refreshSpace (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.destroy (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_PROPERTY** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.isPremium (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_PROPERTY** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_PROPERTY** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.spaceInited (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_PROPERTY** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_PROPERTY** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.spaceID (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_PROPERTY** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.spacePath (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.spaceLoading (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_PROPERTY** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.inited (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_PROPERTY** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.videoCameraController (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updateVehicle (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview - **IMPORTS** -> resource_well.gui.shared.events (Runtime module namespace reference)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_PROPERTY** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.config (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview.setBottomPanel (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._ResourceWellVehiclePreview__onViewClosed (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._getExitEvent (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._ResourceWellVehiclePreview__onViewOpened (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._populate (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._onRegisterFlashComponent (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._dispose (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._processBackClick (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview - **DECLARES_METHOD** -> resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._ResourceWellVehiclePreview__onEventStateUpdated (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.SOUNDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VEHPREVIEW_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)