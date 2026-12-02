# gui.pet_system.bonus_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.pet_system.bonus_helper
- **Objects:** 69
- **Updated:** 2026-12-02 11:14:48

## Objects

### gui.pet_system.bonus_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/pet_system/bonus_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BonusItem", 
    "BonusNameToPromoStr", 
    "BonusResource", 
    "IPetSystemController", 
    "PET_SYSTEM_RESOURCE_TO_TEXT", 
    "PetBonusModel", 
    "PromoBonus", 
    "dependency", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.BonusItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "getActiveBonus", 
    "getAppliedBonusCount", 
    "getAvailableBonuses", 
    "getBonusName", 
    "getBonusResource", 
    "getBonusValue", 
    "getBonusesPerDay", 
    "getPetBonusConfig", 
    "getPetBonuses", 
    "packBonusModelData", 
    "petController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.BonusItem.getActiveBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.BonusItem.getAppliedBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.BonusItem.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.BonusItem.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.BonusItem.getBonusResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.bonus_helper.BonusItem.getBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.BonusItem.getBonusesPerDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.BonusItem.getPetBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.bonus_helper.BonusItem.getPetBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.BonusItem.packBonusModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusIDs, bonusModelsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.BonusResource

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Bonus(resourceType, resourceValue, isPercent)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isPercent", 
    "resourceType", 
    "resourceValue"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.bonus_helper.BonusResource._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.BonusResource"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.bonus_helper.BonusResource._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Bonus object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.BonusResource"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.bonus_helper.BonusResource._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Bonus object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.BonusResource"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.bonus_helper.BonusResource.isPercent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.BonusResource"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.bonus_helper.BonusResource.resourceType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.BonusResource"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.bonus_helper.BonusResource.resourceValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.BonusResource"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.bonus_helper.IPetSystemController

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

### gui.pet_system.bonus_helper.IPetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.bonus_helper.IPetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.bonus_helper.IPetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.bonus_helper.IPetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.bonus_helper.IPetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.bonus_helper.IPetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Animation, Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.pet_system.bonus_helper.IPetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Platform and System Integration

### gui.pet_system.bonus_helper.IPetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.PetBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getName", 
    "getValue", 
    "setId", 
    "setName", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.PetBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.PetBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.PetBonusModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.PetBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.PetBonusModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.PetBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.PetBonusModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.PetBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.PetBonusModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.PetBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.PetBonusModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.PetBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.PetBonusModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.PetBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.PromoBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BONDS", 
    "CREDITS", 
    "CREW", 
    "EVENTS", 
    "SHOWOFF", 
    "TANKXP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.PromoBonus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.bonus_helper.PromoBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.bonus_helper.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.pet_system.bonus_helper.PetBonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.pet_system.bonus_helper.PetBonusModel - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.PetBonusModel.setValue (Runtime class dictionary)
- gui.pet_system.bonus_helper.PetBonusModel - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.PetBonusModel.setName (Runtime class dictionary)
- gui.pet_system.bonus_helper.PetBonusModel - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.PetBonusModel._initialize (Runtime class dictionary)
- gui.pet_system.bonus_helper.PetBonusModel - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.PetBonusModel.getId (Runtime class dictionary)
- gui.pet_system.bonus_helper.PetBonusModel - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.PetBonusModel.getValue (Runtime class dictionary)
- gui.pet_system.bonus_helper.PetBonusModel - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.PetBonusModel.setId (Runtime class dictionary)
- gui.pet_system.bonus_helper.PetBonusModel - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.PetBonusModel.getName (Runtime class dictionary)
- gui.pet_system.bonus_helper.PromoBonus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.pet_system.bonus_helper.PromoBonus - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.PromoBonus._member_type_ (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.bonus_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.BonusItem.getBonusName (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.BonusItem.getAvailableBonuses (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.BonusItem.getPetBonuses (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.BonusItem.packBonusModelData (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.BonusItem.getBonusesPerDay (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.BonusItem.getAppliedBonusCount (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.BonusItem.getActiveBonus (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.BonusItem.getPetBonusConfig (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.BonusItem.getBonusValue (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.BonusItem.getBonusResource (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.bonus_helper.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.bonus_helper.IPetSystemController.petProxy (Runtime property descriptor)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.bonus_helper.IPetSystemController.commandSender (Runtime property descriptor)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.bonus_helper.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.bonus_helper.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.showEventView (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.bonus_helper.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.buyPet (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.bonus_helper.IPetSystemController.requester (Runtime property descriptor)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.bonus_helper.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.IPetSystemController.changePet (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.bonus_helper.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.pet_system.bonus_helper.BonusResource - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.pet_system.bonus_helper.BonusResource - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.BonusResource._replace (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusResource - **DECLARES_PROPERTY** -> gui.pet_system.bonus_helper.BonusResource.resourceType (Runtime property descriptor)
- gui.pet_system.bonus_helper.BonusResource - **DECLARES_PROPERTY** -> gui.pet_system.bonus_helper.BonusResource.resourceValue (Runtime property descriptor)
- gui.pet_system.bonus_helper.BonusResource - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.BonusResource._make (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusResource - **DECLARES_METHOD** -> gui.pet_system.bonus_helper.BonusResource._asdict (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusResource - **DECLARES_PROPERTY** -> gui.pet_system.bonus_helper.BonusResource.isPercent (Runtime property descriptor)
- gui.pet_system.bonus_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.pet_system.bonus_helper - **IMPORTS** -> typing (Runtime module namespace reference)