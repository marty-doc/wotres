# gui.impl.lobby.maps_training.maps_training_result_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.maps_training.maps_training_result_view
- **Objects:** 182
- **Updated:** 2026-12-02 11:12:35

## Objects

### gui.impl.lobby.maps_training.maps_training_result_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/maps_training/maps_training_result_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ArenaType", 
    "BigWorld", 
    "DoneValueEnum", 
    "IBattleResultsService", 
    "IHangarSpace", 
    "IMapsTrainingController", 
    "MapsTrainingResultModel", 
    "MapsTrainingResultView", 
    "MapsTrainingResultWindow", 
    "R", 
    "SCENARIO_INDEXES", 
    "ViewImpl", 
    "ViewSettings", 
    "Waiting", 
    "WindowFlags", 
    "WindowImpl", 
    "_SECONDS_IN_MINUTE", 
    "backport", 
    "dependency", 
    "g_playerEvents", 
    "getDefaultBonusPacker", 
    "showMapsTrainingPage", 
    "switchHangarOverlaySoundFilter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.DoneValueEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DONE", 
    "PARTIALDONE", 
    "UNDONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.DoneValueEnum._member_type_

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
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.DoneValueEnum"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Vehicle Customization

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Camera and View, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Detection and Visibility, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "onEnter", 
    "onExit", 
    "onUpdated", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.isMapsTrainingEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.isMapsTrainingPrbActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.onEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.preferences

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.requestInitialDataFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Client-Server Communication, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.selectMapsTrainingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.setExitSoundState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.setSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.setSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.setSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.showMapsTrainingQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.updateSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_initialize", 
    "getAllTargets", 
    "getDoneValue", 
    "getHangarReady", 
    "getKills", 
    "getMapID", 
    "getMapName", 
    "getModeId", 
    "getRewards", 
    "getRewardsType", 
    "getSelectedScenario", 
    "getSelectedVehicleType", 
    "getTime", 
    "getVehicleImage", 
    "getWasDone", 
    "onClose", 
    "setAllTargets", 
    "setDoneValue", 
    "setHangarReady", 
    "setKills", 
    "setMapID", 
    "setMapName", 
    "setModeId", 
    "setRewards", 
    "setSelectedScenario", 
    "setSelectedVehicleType", 
    "setTime", 
    "setVehicleImage", 
    "setWasDone"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getAllTargets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getDoneValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getHangarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getKills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getMapID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getMapName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getModeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getSelectedScenario

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getSelectedVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getVehicleImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getWasDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setAllTargets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setDoneValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setHangarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setKills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setMapID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setMapName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setModeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setSelectedScenario

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setSelectedVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setVehicleImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setWasDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_MapsTrainingResultView__addListeners", 
    "_MapsTrainingResultView__addRewards", 
    "_MapsTrainingResultView__arenaUniqueID", 
    "_MapsTrainingResultView__getDoneValue", 
    "_MapsTrainingResultView__getDuration", 
    "_MapsTrainingResultView__handleBattleResultsPosted", 
    "_MapsTrainingResultView__isFromNotifications", 
    "_MapsTrainingResultView__onClose", 
    "_MapsTrainingResultView__onDisconnected", 
    "_MapsTrainingResultView__onHangarSpaceCreated", 
    "_MapsTrainingResultView__removeListeners", 
    "_MapsTrainingResultView__setBattleResults", 
    "_MapsTrainingResultView__setHangarReady", 
    "_MapsTrainingResultView__showMapsTrainingPage", 
    "_MapsTrainingResultView__tooltipData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "battleResults", 
    "createToolTip", 
    "hangarSpace", 
    "mapsTrainingController", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__addRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__getDoneValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__getDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__handleBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reusableInfo, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__onHangarSpaceCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__setBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__setHangarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__showMapsTrainingPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.maps_training.maps_training_result_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.maps_training.maps_training_result_view._SECONDS_IN_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.g_playerEvents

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.maps_training_result_view.getDefaultBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.showMapsTrainingPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_result_view.switchHangarOverlaySoundFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (on=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.fini (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.clear (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.postResult (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.init (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setMapID (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setModeId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getTime (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getMapName (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setSelectedVehicleType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getHangarReady (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getMapID (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setVehicleImage (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setDoneValue (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setTime (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getSelectedScenario (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getKills (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setAllTargets (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setSelectedScenario (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getSelectedVehicleType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setMapName (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setWasDone (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setKills (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getWasDone (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getVehicleImage (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getDoneValue (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setHangarReady (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getAllTargets (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getModeId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.reset (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.DoneValueEnum - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.DoneValueEnum - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.DoneValueEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_result_view - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__handleBattleResultsPosted (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__removeListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__addListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView.viewModel (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__onDisconnected (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__setBattleResults (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__setHangarReady (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__getDoneValue (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__addRewards (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__getDuration (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__onHangarSpaceCreated (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__onClose (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__showMapsTrainingPage (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)