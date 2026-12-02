# gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip
- **Objects:** 106
- **Updated:** 2026-12-02 11:13:02

## Objects

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/pet_system/tooltips/pet_storage_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BonusItem", 
    "BonusNameToPromoStr", 
    "IPetSystemController", 
    "PetItem", 
    "PetStorageTooltip", 
    "PetStorageTooltipModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getActiveBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getAppliedBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getBonusResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getBonusesPerDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getPetBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getPetBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.packBonusModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusIDs, bonusModelsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "getActivePetID", 
    "getCurrentNameId", 
    "getDefaultNameId", 
    "getIsDefaultNameLocked", 
    "getPetBreed", 
    "getPetName", 
    "getPetType", 
    "getPetsConfig", 
    "lobbyContext", 
    "petController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getActivePetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getCurrentNameId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getDefaultNameId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getIsDefaultNameLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getPetBreed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getPetType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_PetStorageTooltip__petController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getBonusName", 
    "getBonusValue", 
    "getBreedName", 
    "getCurrentBattleCount", 
    "getIsUnsuitableMode", 
    "getPetID", 
    "getPetNameID", 
    "getPetType", 
    "getTotalBattleCount", 
    "setBonusName", 
    "setBonusValue", 
    "setBreedName", 
    "setCurrentBattleCount", 
    "setIsUnsuitableMode", 
    "setPetID", 
    "setPetNameID", 
    "setPetType", 
    "setTotalBattleCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getBreedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getCurrentBattleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getIsUnsuitableMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getPetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getPetNameID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getPetType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getTotalBattleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setBreedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setCurrentBattleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setIsUnsuitableMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setPetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setPetNameID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setPetType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setTotalBattleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getPetBreed (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getDefaultNameId (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getPetType (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getPetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getIsDefaultNameLocked (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getActivePetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getCurrentNameId (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.petProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.commandSender (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.showEventView (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.buyPet (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.requester (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.changePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getBonusName (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setTotalBattleCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setIsUnsuitableMode (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getIsUnsuitableMode (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setBonusValue (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setCurrentBattleCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setBonusName (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getBreedName (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setPetType (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getTotalBattleCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getBonusValue (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setBreedName (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getCurrentBattleCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getPetType (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getBonusName (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getAvailableBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getPetBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.packBonusModelData (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getBonusesPerDay (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getAppliedBonusCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getActiveBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getPetBonusConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getBonusValue (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getBonusResource (Runtime class dictionary)