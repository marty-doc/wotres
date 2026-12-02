# gui.pet_system.cgf_components.pet_place_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.pet_system.cgf_components.pet_place_component
- **Objects:** 114
- **Updated:** 2026-12-02 11:14:48

## Objects

### gui.pet_system.cgf_components.pet_place_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/pet_system/cgf_components/pet_place_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "ILobbyContext", 
    "IPetSystemController", 
    "List", 
    "Math", 
    "PET_RTPC_DOG_TYPE", 
    "PetPlaceComponent", 
    "PetPlaceName", 
    "PetPrefabSystem", 
    "PetsConsts", 
    "WWISE", 
    "_ActivePrefabInfo", 
    "_LoadingPrefabInfo", 
    "dependency", 
    "getPetPrefabByID", 
    "namedtuple", 
    "partial", 
    "pet_constants", 
    "registerComponent", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ComponentProperty"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ComponentProperty"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ComponentProperty"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ComponentProperty"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ComponentProperty"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Localization and Text

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Localization and Text

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController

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

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Animation, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.List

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
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.List"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.PET_RTPC_DOG_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

RTPC_ext_pet_system_dog_type

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.PetPlaceComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "names", 
    "placeName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.PetPlaceName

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

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "PlaceIterate", 
    "PlacementActivated", 
    "Reactions", 
    "_PetPrefabSystem__onServerSettingsChanged", 
    "_activePet", 
    "_createPet", 
    "_loadingPet", 
    "_onPrefabLoaded", 
    "_removePet", 
    "_setRTPC", 
    "lobbyContext", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onUpdatePetPlace", 
    "petController", 
    "update", 
    "updateActivePet"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._PetPrefabSystem__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._createPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefabPath, placeGO, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._onPrefabLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadingPet, petID, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._removePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._setRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.onUpdatePetPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petPlaceName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.updateActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.PetsConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "CONFIG_NAME", 
    "PET", 
    "PETS", 
    "PET_BATTLE_PREFAB", 
    "PET_BONUSES", 
    "PET_BONUS_IDS", 
    "PET_BREED", 
    "PET_EVENTS", 
    "PET_EVENT_IDS", 
    "PET_ID", 
    "PET_NAMES", 
    "PET_NAMES_DEFAULT", 
    "PET_NAMES_DEFAULT_LOCKED", 
    "PET_NAMES_UNLOCKED", 
    "PET_NOT_IN_SHOP", 
    "PET_PREFAB", 
    "PET_PRICE", 
    "PET_SYNERGY_GROUP_ID", 
    "PET_TYPE", 
    "STOCK_NAMES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ActivePrefabInfo(petID, prefabGO)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "petID", 
    "prefabGO"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ActivePrefabInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ActivePrefabInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo.petID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo.prefabGO

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_LoadingPrefabInfo(prefabPath, placeGO, petID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "petID", 
    "placeGO", 
    "prefabPath"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, File System and Packages, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _LoadingPrefabInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _LoadingPrefabInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo.petID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo.placeGO

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo.prefabPath

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo"
}

**Additional Topics:** User Interface, Equipment and Consumables, File System and Packages, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.getPetPrefabByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.pet_place_component.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

## Relationships

- gui.pet_system.cgf_components.pet_place_component - **IMPORTS** -> pet_system_common.pet_constants (Runtime module namespace reference)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._createPet (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._setRTPC (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.update (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.updateActivePet (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._removePet (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.onMappingLoaded (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._onPrefabLoaded (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.onMappingUnloaded (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._PetPrefabSystem__onServerSettingsChanged (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.onUpdatePetPlace (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.petProxy (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.commandSender (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.showEventView (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.buyPet (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.requester (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.changePet (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component.List - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.List._gorg (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPlaceName - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.update (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.clear (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo.prefabPath (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo._make (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo._replace (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo.placeGO (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo._asdict (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo.petID (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo._make (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo._replace (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo._asdict (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo.prefabGO (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo.petID (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component.ComponentProperty - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component.ComponentProperty.index (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.ComponentProperty - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component.ComponentProperty.name (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.ComponentProperty - **DECLARES_METHOD** -> gui.pet_system.cgf_components.pet_place_component.ComponentProperty.applyIndex (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ComponentProperty - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component.ComponentProperty.ownerName (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.ComponentProperty - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.pet_place_component.ComponentProperty.metadata (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.pet_system.cgf_components.pet_place_component - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.pet_system.cgf_components.pet_place_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.pet_system.cgf_components.pet_place_component.PetPlaceComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.pet_system.cgf_components.pet_place_component.PetsConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)