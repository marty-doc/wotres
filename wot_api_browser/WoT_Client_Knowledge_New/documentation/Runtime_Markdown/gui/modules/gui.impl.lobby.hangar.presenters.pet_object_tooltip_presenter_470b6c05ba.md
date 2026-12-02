# gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter
- **Objects:** 101
- **Updated:** 2026-12-02 11:12:13

## Objects

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "EVENT_NAME_FORMAT", 
    "INVALID_EVENT_ID", 
    "INVALID_PET_ID", 
    "IPetSystemController", 
    "PetHangarObject", 
    "PetItem", 
    "PetObjectHoverEvent", 
    "PetObjectTooltipModel", 
    "PetObjectTooltipPresenter", 
    "PetStateBehavior", 
    "PetStorageTooltip", 
    "PetSystemEvent", 
    "R", 
    "ViewComponent", 
    "_Tooltips", 
    "absolute_import", 
    "backport", 
    "createSimpleTooltip", 
    "dependency", 
    "g_eventBus"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.EVENT_NAME_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

event_{0:d}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.INVALID_EVENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.INVALID_PET_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetHangarObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "PET", 
    "STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getActivePetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getCurrentNameId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getDefaultNameId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getIsDefaultNameLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getPetBreed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getPetType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectHoverEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "HOVER_IN", 
    "HOVER_OUT"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIs3dObjectTooltipVisible", 
    "getIsStorageTooltipVisible", 
    "setIs3dObjectTooltipVisible", 
    "setIsStorageTooltipVisible"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel.getIs3dObjectTooltipVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel.getIsStorageTooltipVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel.setIs3dObjectTooltipVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel.setIsStorageTooltipVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PetObjectTooltipPresenter__getTooltipToShow", 
    "_PetObjectTooltipPresenter__onHoverInEvent", 
    "_PetObjectTooltipPresenter__onHoverOutEvent", 
    "_PetObjectTooltipPresenter__petController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getListeners", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._PetObjectTooltipPresenter__getTooltipToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hoveredObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverInEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverOutEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStateBehavior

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetSystemEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LAST_SEEN_SYNERGY_LEVEL_UPDATED", 
    "MEDAL_ANIMATION_SHOW", 
    "PET_OBJECT_PRESENTER_CLOSING", 
    "PET_OBJECT_PRESENTER_LOADING", 
    "PET_SEQUENCE", 
    "SEEN_IN_STORAGE_PET_IDS_UPDATED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter._Tooltips

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "EVENT", 
    "NONE", 
    "STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.createSimpleTooltip

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._PetObjectTooltipPresenter__getTooltipToShow (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverInEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverOutEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel.setIs3dObjectTooltipVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel.getIs3dObjectTooltipVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel.setIsStorageTooltipVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel.getIsStorageTooltipVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectHoverEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.petProxy (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.commandSender (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.showEventView (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.buyPet (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.requester (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.changePet (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter._Tooltips - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getPetBreed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getDefaultNameId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getPetType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getPetName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getIsDefaultNameLocked (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getActivePetID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getCurrentNameId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStateBehavior - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetHangarObject - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetSystemEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)