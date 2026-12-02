# gui.pet_system.synergy_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.pet_system.synergy_helper
- **Objects:** 54
- **Updated:** 2026-12-02 11:14:51

## Objects

### gui.pet_system.synergy_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/pet_system/synergy_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "IPetSystemController", 
    "SynergyItem", 
    "SynergyProgress", 
    "dependency", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController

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

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.synergy_helper.IPetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.synergy_helper.IPetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.synergy_helper.IPetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.synergy_helper.IPetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.synergy_helper.IPetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Animation, Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.pet_system.synergy_helper.IPetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Platform and System Integration

### gui.pet_system.synergy_helper.IPetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.SynergyItem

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.SynergyItem.getSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.SynergyItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.SynergyItem.getSynergyLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.SynergyItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.SynergyItem.getSynergyPoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.SynergyItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.SynergyItem.getSynergyProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.SynergyItem"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.pet_system.synergy_helper.SynergyItem.isFirstClickSynergyAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.SynergyItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.SynergyItem.isMaxSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.SynergyItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.SynergyProgress

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SynergyProgress(cPoints, maxPoints)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cPoints", 
    "maxPoints"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.SynergyProgress._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.SynergyProgress"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.SynergyProgress._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SynergyProgress object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.SynergyProgress"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.SynergyProgress._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SynergyProgress object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.synergy_helper.SynergyProgress"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.SynergyProgress.cPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.SynergyProgress"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.SynergyProgress.maxPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.SynergyProgress"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.synergy_helper.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.pet_system.synergy_helper.IPetSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.synergy_helper.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.synergy_helper.IPetSystemController.petProxy (Runtime property descriptor)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.synergy_helper.IPetSystemController.commandSender (Runtime property descriptor)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.synergy_helper.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.synergy_helper.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.showEventView (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.synergy_helper.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.buyPet (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.synergy_helper.IPetSystemController.requester (Runtime property descriptor)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.synergy_helper.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.IPetSystemController.changePet (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.synergy_helper.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.pet_system.synergy_helper.SynergyProgress - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.pet_system.synergy_helper.SynergyProgress - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.SynergyProgress._replace (Runtime class dictionary)
- gui.pet_system.synergy_helper.SynergyProgress - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.SynergyProgress._make (Runtime class dictionary)
- gui.pet_system.synergy_helper.SynergyProgress - **DECLARES_PROPERTY** -> gui.pet_system.synergy_helper.SynergyProgress.cPoints (Runtime property descriptor)
- gui.pet_system.synergy_helper.SynergyProgress - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.SynergyProgress._asdict (Runtime class dictionary)
- gui.pet_system.synergy_helper.SynergyProgress - **DECLARES_PROPERTY** -> gui.pet_system.synergy_helper.SynergyProgress.maxPoints (Runtime property descriptor)
- gui.pet_system.synergy_helper.SynergyItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.synergy_helper.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.SynergyItem.isFirstClickSynergyAvailable (Runtime class dictionary)
- gui.pet_system.synergy_helper.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.SynergyItem.getSynergyProgression (Runtime class dictionary)
- gui.pet_system.synergy_helper.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.SynergyItem.getSynergyLevels (Runtime class dictionary)
- gui.pet_system.synergy_helper.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.SynergyItem.getSynergyLevel (Runtime class dictionary)
- gui.pet_system.synergy_helper.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.SynergyItem.getSynergyPoints (Runtime class dictionary)
- gui.pet_system.synergy_helper.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.synergy_helper.SynergyItem.isMaxSynergyLevel (Runtime class dictionary)
- gui.pet_system.synergy_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.pet_system.synergy_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)