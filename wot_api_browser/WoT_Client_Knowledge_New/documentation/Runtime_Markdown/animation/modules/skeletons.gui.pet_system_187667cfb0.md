# skeletons.gui.pet_system

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.pet_system
- **Objects:** 52
- **Updated:** 2026-12-02 11:22:47

## Objects

### skeletons.gui.pet_system

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/pet_system.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IGameController", 
    "IPetSystemController", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.pet_system.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.pet_system.IPetSystemController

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

### skeletons.gui.pet_system.IPetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.pet_system.IPetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.pet_system.IPetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.pet_system.IPetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.pet_system.IPetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.pet_system.IPetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.pet_system.IPetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.pet_system.IPetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.pet_system.IPetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.pet_system.IPetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.pet_system.IPetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- skeletons.gui.pet_system.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.pet_system.IGameController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IGameController.onLobbyStarted (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IGameController.fini (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IGameController.init (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IGameController.onConnected (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IGameController.onServerReplayExiting (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IGameController.onDisconnected (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IGameController.onServerReplayEntering (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IGameController.onLobbyInited (Runtime class dictionary)
- skeletons.gui.pet_system - **IMPORTS** -> typing (Runtime module namespace reference)
- skeletons.gui.pet_system.IPetSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_PROPERTY** -> skeletons.gui.pet_system.IPetSystemController.storageProxy (Runtime property descriptor)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_PROPERTY** -> skeletons.gui.pet_system.IPetSystemController.petProxy (Runtime property descriptor)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_PROPERTY** -> skeletons.gui.pet_system.IPetSystemController.commandSender (Runtime property descriptor)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.getStateBehavior (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.getActiveEvent (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.sendFirstClick (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_PROPERTY** -> skeletons.gui.pet_system.IPetSystemController.isEnabled (Runtime property descriptor)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_PROPERTY** -> skeletons.gui.pet_system.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.addPetDev (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.onStorageExited (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.onStorageEntered (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.getPetsConfig (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.getAvailableNames (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.showEventView (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_PROPERTY** -> skeletons.gui.pet_system.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.buyPet (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.getBonusConfig (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_PROPERTY** -> skeletons.gui.pet_system.IPetSystemController.requester (Runtime property descriptor)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.getActivePet (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_PROPERTY** -> skeletons.gui.pet_system.IPetSystemController.petInHangar (Runtime property descriptor)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.selectPetName (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.addSynergyDev (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.selectActivePet (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_METHOD** -> skeletons.gui.pet_system.IPetSystemController.changePet (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController - **DECLARES_PROPERTY** -> skeletons.gui.pet_system.IPetSystemController.isInStorage (Runtime property descriptor)