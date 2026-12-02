# gui.pet_system.pet_animation_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/gui.pet_system.pet_animation_helper
- **Objects:** 130
- **Updated:** 2026-12-02 11:14:49

## Objects

### gui.pet_system.pet_animation_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/pet_system/pet_animation_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AnimationStateName", 
    "CallbackDelayer", 
    "Event", 
    "EventManager", 
    "IHangarSpace", 
    "IPetSystemController", 
    "PET_LOGIN_TIME_DELAY", 
    "PET_MOVE_TO_STORAGE_TIME_DELAY", 
    "PetPlaceName", 
    "PetPrefabProxy", 
    "PetStateBehavior", 
    "PetStaticTrigger", 
    "PetTrigger", 
    "StoragePrefabProxy", 
    "StorageStaticTrigger", 
    "SynergyItem", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.AnimationStateName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "DISABLED", 
    "HIDDEN", 
    "PROMOTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.pet_system.pet_animation_helper.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.pet_system.pet_animation_helper.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.pet_system.pet_animation_helper.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.pet_system.pet_animation_helper.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.pet_system.pet_animation_helper.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.pet_system.pet_animation_helper.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.pet_system.pet_animation_helper.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.pet_system.pet_animation_helper.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.pet_system.pet_animation_helper.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### gui.pet_system.pet_animation_helper.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.pet_system.pet_animation_helper.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### gui.pet_system.pet_animation_helper.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.pet_system.pet_animation_helper.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.pet_system.pet_animation_helper.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_animation_helper.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### gui.pet_system.pet_animation_helper.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.pet_system.pet_animation_helper.IPetSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "haveActivePromotion", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "onStorageEntered", 
    "onStorageExited", 
    "onUpdateActivePet", 
    "onUpdateAppliedBonus", 
    "onUpdateCanInteractInHangar", 
    "onUpdateEventData", 
    "onUpdatePrefab", 
    "onUpdateSynergy", 
    "onUpdateUnlockedPetsIDs", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.pet_system.pet_animation_helper.IPetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.pet_system.pet_animation_helper.IPetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.pet_system.pet_animation_helper.IPetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.pet_system.pet_animation_helper.IPetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.pet_system.pet_animation_helper.IPetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.pet_system.pet_animation_helper.IPetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.pet_system.pet_animation_helper.IPetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.pet_system.pet_animation_helper.IPetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.IPetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.pet_system.pet_animation_helper.IPetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PET_LOGIN_TIME_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### gui.pet_system.pet_animation_helper.PET_MOVE_TO_STORAGE_TIME_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### gui.pet_system.pet_animation_helper.PetPlaceName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_PetPrefabProxy__onMoveToStorage", 
    "cameraIdle", 
    "clear", 
    "closeEventScreen", 
    "exitStorage", 
    "firstClick", 
    "getPlaceName", 
    "gotMedal", 
    "hangarSpace", 
    "login", 
    "moveToStorage", 
    "onServerSettingsChanged", 
    "openEventScreen", 
    "petPrefabState", 
    "petStaticTrigger", 
    "petSynergyLevel", 
    "placeName", 
    "setPetStaticTrigger", 
    "setPlaceName", 
    "setPrefabStateName", 
    "setSynergyLevel", 
    "stopMoveToStorage", 
    "triggerAnimation", 
    "updateClientDiff"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy._PetPrefabProxy__onMoveToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.cameraIdle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAFK)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.closeEventScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.exitStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.firstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.getPlaceName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.gotMedal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.moveToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.openEventScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.petPrefabState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.petStaticTrigger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.petSynergyLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.placeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.setPetStaticTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, staticTrigger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.setPlaceName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, placeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.setPrefabStateName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.setSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, synergyLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.stopMoveToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.triggerAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetPrefabProxy.updateClientDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetStateBehavior

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BASIC", 
    "CALM", 
    "HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetStaticTrigger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFK", 
    "EVENT", 
    "IDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.PetTrigger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "FIRST_CLICK", 
    "FROM_EVENT_SCREEN", 
    "FROM_STORAGE", 
    "LOGIN", 
    "MEDAL", 
    "PBH_HIGHLIGHT", 
    "TO_EVENT_SCREEN", 
    "TO_STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.StoragePrefabProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "onServerSettingsChanged", 
    "setStorageStaticTrigger", 
    "storageStaticTrigger", 
    "updateClientDiff"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.StoragePrefabProxy.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.StoragePrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.StoragePrefabProxy.onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.StoragePrefabProxy"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.StoragePrefabProxy.setStorageStaticTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, staticTrigger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.StoragePrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.StoragePrefabProxy.storageStaticTrigger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.StoragePrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.StoragePrefabProxy.updateClientDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.StoragePrefabProxy"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.StorageStaticTrigger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DISABLED", 
    "EMPTY", 
    "IDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.SynergyItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getSynergyLevel", 
    "getSynergyLevels", 
    "getSynergyPoints", 
    "getSynergyProgression", 
    "isFirstClickSynergyAvailable", 
    "isMaxSynergyLevel", 
    "petController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.SynergyItem.getSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.SynergyItem.getSynergyLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.SynergyItem.getSynergyPoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.SynergyItem.getSynergyProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.pet_system.pet_animation_helper.SynergyItem.isFirstClickSynergyAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.pet_system.pet_animation_helper.SynergyItem.isMaxSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_animation_helper.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- gui.pet_system.pet_animation_helper.StoragePrefabProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.StoragePrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.StoragePrefabProxy.setStorageStaticTrigger (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.StoragePrefabProxy - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.StoragePrefabProxy.storageStaticTrigger (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.StoragePrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.StoragePrefabProxy.clear (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.StoragePrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.StoragePrefabProxy.updateClientDiff (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.StoragePrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.StoragePrefabProxy.onServerSettingsChanged (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IPetSystemController.petProxy (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IPetSystemController.commandSender (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.showEventView (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.buyPet (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IPetSystemController.requester (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IPetSystemController.changePet (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.EventManager - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.EventManager.hasAnyListener (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.EventManager - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.EventManager.clear (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.EventManager - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.EventManager.register (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetTrigger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.PetStateBehavior - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.PetPlaceName - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.CallbackDelayer - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.CallbackDelayer - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.CallbackDelayer - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.CallbackDelayer - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.CallbackDelayer - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.CallbackDelayer.destroy (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.CallbackDelayer - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.pet_system.pet_animation_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.pet_system.pet_animation_helper.PetStaticTrigger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IHangarSpace.space (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.init (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.destroy (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IHangarSpace.isPremium (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IHangarSpace.spaceID (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IHangarSpace.spacePath (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IHangarSpace.inited (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.SynergyItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.SynergyItem.isFirstClickSynergyAvailable (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.SynergyItem.getSynergyProgression (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.SynergyItem.getSynergyLevels (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.SynergyItem.getSynergyLevel (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.SynergyItem.getSynergyPoints (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.SynergyItem.isMaxSynergyLevel (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.getPlaceName (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.placeName (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.gotMedal (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.closeEventScreen (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.onServerSettingsChanged (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.triggerAnimation (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.setPetStaticTrigger (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.openEventScreen (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.setSynergyLevel (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy._PetPrefabProxy__onMoveToStorage (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.login (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.setPrefabStateName (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.petSynergyLevel (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.firstClick (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.setPlaceName (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.clear (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.updateClientDiff (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.exitStorage (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.stopMoveToStorage (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.petStaticTrigger (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.moveToStorage (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_PROPERTY** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.petPrefabState (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.PetPrefabProxy.cameraIdle (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.AnimationStateName - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.StorageStaticTrigger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.Event - **DECLARES_METHOD** -> gui.pet_system.pet_animation_helper.Event.clear (Runtime class dictionary)