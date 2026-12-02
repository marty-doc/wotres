# skeletons.gui.shared.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.shared.utils
- **Objects:** 119
- **Updated:** 2026-12-02 11:22:48

## Objects

### skeletons.gui.shared.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/shared/utils/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "Dict", 
    "IHangarSpace", 
    "IHangarSpaceReloader", 
    "IItemsRequester", 
    "IRaresCache", 
    "Optional", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "requesters"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.Dict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IHangarSpace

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### skeletons.gui.shared.utils.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### skeletons.gui.shared.utils.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### skeletons.gui.shared.utils.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### skeletons.gui.shared.utils.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### skeletons.gui.shared.utils.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### skeletons.gui.shared.utils.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### skeletons.gui.shared.utils.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### skeletons.gui.shared.utils.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### skeletons.gui.shared.utils.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### skeletons.gui.shared.utils.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### skeletons.gui.shared.utils.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpaceReloader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "changeHangarSpace", 
    "destroy", 
    "hangarSpacePath", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpaceReloader.changeHangarSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpaceReloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IHangarSpaceReloader.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpaceReloader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IHangarSpaceReloader.hangarSpacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpaceReloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, File System and Packages, User Interface

### skeletons.gui.shared.utils.IHangarSpaceReloader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpaceReloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.shared.utils.IItemsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "achievements20", 
    "anonymizer", 
    "badges", 
    "battlePass", 
    "battleRoyale", 
    "blueprints", 
    "challenges", 
    "doesVehicleExist", 
    "dossiers", 
    "epicMetaGame", 
    "festivity", 
    "freeTankmenBerthsCount", 
    "gameRestrictions", 
    "getAccountDossier", 
    "getBadgeByID", 
    "getBadges", 
    "getBattleRoyaleStats", 
    "getClanInfo", 
    "getCrewSkin", 
    "getDismissedTankmen", 
    "getDogTag", 
    "getInventoryTankmen", 
    "getInventoryTankmenRO", 
    "getItem", 
    "getItemByCD", 
    "getItems", 
    "getItemsAsync", 
    "getLayout", 
    "getLayoutState", 
    "getLayoutsVehicleCopy", 
    "getPreviousItem", 
    "getReceivedBadges", 
    "getServiceRecordCustomization", 
    "getStockVehicle", 
    "getStyles", 
    "getTankman", 
    "getTankmanDossier", 
    "getTankmen", 
    "getTypedItemsByCDs", 
    "getVehPostProgression", 
    "getVehicle", 
    "getVehicleCopy", 
    "getVehicleCopyByCD", 
    "getVehicleDossier", 
    "getVehicleDossiersIterator", 
    "getVehicles", 
    "getWTR", 
    "giftSystem", 
    "goodies", 
    "hasAnyTmanInBarracks", 
    "invalidateCache", 
    "inventory", 
    "onDisconnected", 
    "petSystem", 
    "ranked", 
    "recycleBin", 
    "removeUnsuitableTankmen", 
    "requestUserDossier", 
    "requestUserVehicleDossier", 
    "sessionStats", 
    "shop", 
    "stats", 
    "tankmenInBarracksCount", 
    "tankmenStatsCache", 
    "tokens", 
    "unloadUserDossier", 
    "vehicleRotation"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.achievements20

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.anonymizer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.badges

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.battlePass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IItemsRequester.battleRoyale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IItemsRequester.blueprints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.challenges

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.doesVehicleExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.dossiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.epicMetaGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.festivity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.freeTankmenBerthsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.gameRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getBadgeByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badgeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getBadges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getBattleRoyaleStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IItemsRequester.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IItemsRequester.getCrewSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skinID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IItemsRequester.getDismissedTankmen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getDogTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getInventoryTankmen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getInventoryTankmenRO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, nationID, innationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getItemsAsync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getLayout

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getLayoutState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getLayoutsVehicleCopy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getPreviousItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, invDataIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getReceivedBadges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getServiceRecordCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IItemsRequester.getStockVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IItemsRequester.getTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getTankmen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getVehicleCopy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getVehicleCopyByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getVehicleDossiersIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.getWTR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.giftSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.goodies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.hasAnyTmanInBarracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.invalidateCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.inventory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.petSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.ranked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IItemsRequester.recycleBin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.removeUnsuitableTankmen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.requestUserDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.requestUserVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, vehTypeCompDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.sessionStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.shop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.stats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.tankmenInBarracksCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.tankmenStatsCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.tokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.unloadUserDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IItemsRequester.vehicleRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.IRaresCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "getAchievementImageUrl", 
    "getConditions", 
    "getDescription", 
    "getHeroInfo", 
    "getImageData", 
    "getTitle", 
    "isLocallyLoaded", 
    "onImageReceived", 
    "onTextReceived", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IRaresCache.getAchievementImageUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgType, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.shared.utils.IRaresCache.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IRaresCache.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IRaresCache.getHeroInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IRaresCache.getImageData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgType, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IRaresCache.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IRaresCache.isLocallyLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.IRaresCache.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listOfIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.shared.utils.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.shared.utils.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- skeletons.gui.shared.utils - **IMPORTS** -> skeletons.gui.shared.utils.requesters (Runtime module namespace reference)
- skeletons.gui.shared.utils.IRaresCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.shared.utils.IRaresCache - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IRaresCache.getDescription (Runtime class dictionary)
- skeletons.gui.shared.utils.IRaresCache - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IRaresCache.request (Runtime class dictionary)
- skeletons.gui.shared.utils.IRaresCache - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IRaresCache.getAchievementImageUrl (Runtime class dictionary)
- skeletons.gui.shared.utils.IRaresCache - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IRaresCache.getImageData (Runtime class dictionary)
- skeletons.gui.shared.utils.IRaresCache - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IRaresCache.isLocallyLoaded (Runtime class dictionary)
- skeletons.gui.shared.utils.IRaresCache - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IRaresCache.getTitle (Runtime class dictionary)
- skeletons.gui.shared.utils.IRaresCache - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IRaresCache.getConditions (Runtime class dictionary)
- skeletons.gui.shared.utils.IRaresCache - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IRaresCache.getHeroInfo (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpaceReloader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.shared.utils.IHangarSpaceReloader - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpaceReloader.init (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpaceReloader - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpaceReloader.changeHangarSpace (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpaceReloader - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpaceReloader.destroy (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpaceReloader - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IHangarSpaceReloader.hangarSpacePath (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.shop (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.sessionStats (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getTypedItemsByCDs (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.vehicleRotation (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.battlePass (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getVehicle (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.badges (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.tankmenStatsCache (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getTankmen (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.giftSystem (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getStyles (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getVehicles (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getAccountDossier (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.anonymizer (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getClanInfo (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.hasAnyTmanInBarracks (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getInventoryTankmenRO (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.festivity (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getInventoryTankmen (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getStockVehicle (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getVehicleDossier (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.tokens (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getTankman (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getVehicleCopyByCD (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.recycleBin (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.epicMetaGame (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getPreviousItem (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.blueprints (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.ranked (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getVehicleDossiersIterator (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.battleRoyale (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.doesVehicleExist (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.removeUnsuitableTankmen (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.dossiers (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getItemByCD (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getLayout (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.goodies (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.requestUserDossier (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.challenges (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getItemsAsync (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.unloadUserDossier (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getBadgeByID (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getCrewSkin (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getVehicleCopy (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.stats (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getTankmanDossier (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.gameRestrictions (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.petSystem (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getDogTag (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getReceivedBadges (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getBadges (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.invalidateCache (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.inventory (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IItemsRequester.achievements20 (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getVehPostProgression (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getItems (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getDismissedTankmen (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.tankmenInBarracksCount (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getItem (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getWTR (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getServiceRecordCustomization (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getLayoutsVehicleCopy (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.requestUserVehicleDossier (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.freeTankmenBerthsCount (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getBattleRoyaleStats (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.getLayoutState (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IItemsRequester.onDisconnected (Runtime class dictionary)
- skeletons.gui.shared.utils.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- skeletons.gui.shared.utils.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- skeletons.gui.shared.utils.Dict - **DECLARES_METHOD** -> skeletons.gui.shared.utils.Dict._gorg (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.getAnchorParams (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IHangarSpace.isModelLoaded (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.removeVehicle (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IHangarSpace.visibilityMask (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IHangarSpace.space (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.init (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.refreshSpace (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.destroy (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IHangarSpace.isPremium (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IHangarSpace.spaceInited (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IHangarSpace.spaceID (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IHangarSpace.spacePath (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.spaceLoading (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IHangarSpace.inited (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_PROPERTY** -> skeletons.gui.shared.utils.IHangarSpace.videoCameraController (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace - **DECLARES_METHOD** -> skeletons.gui.shared.utils.IHangarSpace.updateVehicle (Runtime class dictionary)