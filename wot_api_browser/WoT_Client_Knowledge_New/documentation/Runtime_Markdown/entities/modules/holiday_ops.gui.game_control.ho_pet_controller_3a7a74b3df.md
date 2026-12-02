# holiday_ops.gui.game_control.ho_pet_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/holiday_ops.gui.game_control.ho_pet_controller
- **Objects:** 97
- **Updated:** 2026-12-02 11:18:33

## Objects

### holiday_ops.gui.game_control.ho_pet_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_pet_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HOPetController", 
    "HOStoragePrefabProxy", 
    "IFriendServiceController", 
    "PetSystemController", 
    "StoragePrefabProxy", 
    "StorageStaticTrigger", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_pet_controller.HOPetController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_HOPetController__friendService", 
    "_HOPetController__onFriendHangarUpdated", 
    "_addListeners", 
    "_removeListeners", 
    "getPetIDInHangar"
  ], 
  "bases": [
    "gui.pet_system.pet_controller.PetSystemController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_pet_controller.HOPetController._HOPetController__onFriendHangarUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.HOPetController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.HOPetController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.HOPetController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_pet_controller.HOPetController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.HOPetController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_pet_controller.HOPetController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.HOPetController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_pet_controller.HOStoragePrefabProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOStoragePrefabProxy__friendService", 
    "storageStaticTrigger"
  ], 
  "bases": [
    "gui.pet_system.pet_animation_helper.StoragePrefabProxy"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_pet_controller.HOStoragePrefabProxy.storageStaticTrigger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.HOStoragePrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "_OPEN_EVENT_COOLDOWN", 
    "_PetSystemController__cameraIdle", 
    "_PetSystemController__getRandomPromoPetID", 
    "_PetSystemController__hangarGuiCtrl", 
    "_PetSystemController__hangarLoadingController", 
    "_PetSystemController__onClientUpdated", 
    "_PetSystemController__onPetObjectPresenterClosing", 
    "_PetSystemController__onPetObjectPresenterLoading", 
    "_PetSystemController__onServerSettingsChanged", 
    "_PetSystemController__openEvent", 
    "_PetSystemController__playSound", 
    "_PetSystemController__showMedalAnimation", 
    "_addListeners", 
    "_onHangarLoadedAfterLogin", 
    "_removeListeners", 
    "activateEvent", 
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "fadeManager", 
    "fini", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getCurrentName", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getSystemConfig", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "handleChat", 
    "hangarSpace", 
    "haveActivePromotion", 
    "init", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "itemsCache", 
    "lobbyContext", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onStorageEntered", 
    "onStorageExited", 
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
    "gui.prb_control.entities.listener.IGlobalListener", 
    "skeletons.gui.pet_system.IPetSystemController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__cameraIdle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__getRandomPromoPetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__onClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__onPetObjectPresenterClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__onPetObjectPresenterLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__openEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__showMedalAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._onHangarLoadedAfterLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.activateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getCurrentName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getSystemConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.handleChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy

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

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.setStorageStaticTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, staticTrigger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.storageStaticTrigger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.updateClientDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_pet_controller.StorageStaticTrigger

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

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.setStorageStaticTrigger (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.storageStaticTrigger (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.updateClientDiff (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.HOStoragePrefabProxy - **INHERITS** -> gui.pet_system.pet_animation_helper.StoragePrefabProxy (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_pet_controller.HOStoragePrefabProxy - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.HOStoragePrefabProxy.storageStaticTrigger (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **INHERITS** -> skeletons.gui.pet_system.IPetSystemController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.storageProxy (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.petProxy (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.canInteractInHangar (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.handleChat (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.commandSender (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.sendFirstClick (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isEnabled (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isInEventFullscreen (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getGeneralConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onStorageEntered (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.addPetDev (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetsPromoConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._removeListeners (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._addListeners (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetIDInHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetsConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.petInHangar (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.addSynergyDev (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._onHangarLoadedAfterLogin (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getAvailableNames (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.changePet (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getAvailableBonuses (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__getRandomPromoPetID (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__showMedalAnimation (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.selectPetStateBehavior (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getStateBehavior (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetEventConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getUnlockedPets (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.haveActivePromotion (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__onClientUpdated (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.activateEvent (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isFirstClickEnable (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onStorageExited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getCurrentName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__playSound (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__onPetObjectPresenterClosing (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.showEventView (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getSystemConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__openEvent (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.buyPet (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onAccountBecomeNonPlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getBonusConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.requester (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetSynergyConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getActivePet (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__onPetObjectPresenterLoading (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.selectPetName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getActiveEvent (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.selectActivePet (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__cameraIdle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isInStorage (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_pet_controller.HOPetController - **INHERITS** -> gui.pet_system.pet_controller.PetSystemController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_pet_controller.HOPetController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.HOPetController._HOPetController__onFriendHangarUpdated (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.HOPetController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.HOPetController.getPetIDInHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.HOPetController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.HOPetController._addListeners (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.HOPetController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.HOPetController._removeListeners (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.StorageStaticTrigger - **INHERITS** -> __builtin__.object (Runtime class __bases__)