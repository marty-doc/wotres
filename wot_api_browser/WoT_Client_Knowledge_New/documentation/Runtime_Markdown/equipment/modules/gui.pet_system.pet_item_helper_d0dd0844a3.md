# gui.pet_system.pet_item_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.pet_system.pet_item_helper
- **Objects:** 105
- **Updated:** 2026-12-02 11:14:50

## Objects

### gui.pet_system.pet_item_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/pet_system/pet_item_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BonusItem", 
    "BonusNameToPromoStr", 
    "ILobbyContext", 
    "IPetSystemController", 
    "PET_NAME_FORMAT", 
    "PetItem", 
    "PromoBonus", 
    "PromoPetItem", 
    "R", 
    "backport", 
    "dependency", 
    "first", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.BonusItem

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

### gui.pet_system.pet_item_helper.BonusItem.getActiveBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.BonusItem.getAppliedBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.BonusItem.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.BonusItem.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.BonusItem.getBonusResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_item_helper.BonusItem.getBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.BonusItem.getBonusesPerDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.BonusItem.getPetBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_item_helper.BonusItem.getPetBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.BonusItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.BonusItem.packBonusModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusIDs, bonusModelsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.BonusItem"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.pet_system.pet_item_helper.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.pet_system.pet_item_helper.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController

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

### gui.pet_system.pet_item_helper.IPetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_item_helper.IPetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_item_helper.IPetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_item_helper.IPetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_item_helper.IPetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_item_helper.IPetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Animation, Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.pet_system.pet_item_helper.IPetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_item_helper.IPetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_item_helper.IPetSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.PET_NAME_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

petName_{0:d}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.PetItem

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.PetItem.getActivePetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.PetItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.PetItem.getCurrentNameId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.PetItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.PetItem.getDefaultNameId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.PetItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.PetItem.getIsDefaultNameLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.PetItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.PetItem.getPetBreed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.PetItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.PetItem.getPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.PetItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.PetItem.getPetType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.PetItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.PetItem.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.PetItem"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_item_helper.PromoBonus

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

### gui.pet_system.pet_item_helper.PromoBonus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.PromoBonus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.PromoPetItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getCurrentNameId", 
    "getPetBenefits", 
    "getPetsPromoConfig", 
    "getPromoShopUrl", 
    "getPromoUrl"
  ], 
  "bases": [
    "gui.pet_system.pet_item_helper.PetItem"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.PromoPetItem.getCurrentNameId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.PromoPetItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.PromoPetItem.getPetBenefits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.PromoPetItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.PromoPetItem.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.PromoPetItem"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_item_helper.PromoPetItem.getPromoShopUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.PromoPetItem"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.pet_system.pet_item_helper.PromoPetItem.getPromoUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_item_helper.PromoPetItem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.pet_item_helper.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_item_helper.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.pet_system.pet_item_helper.PromoBonus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.pet_system.pet_item_helper.PromoBonus - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.PromoBonus._member_type_ (Runtime class dictionary)
- gui.pet_system.pet_item_helper.PetItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_item_helper.PetItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.PetItem.getPetBreed (Runtime class dictionary)
- gui.pet_system.pet_item_helper.PetItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.PetItem.getDefaultNameId (Runtime class dictionary)
- gui.pet_system.pet_item_helper.PetItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.PetItem.getPetType (Runtime class dictionary)
- gui.pet_system.pet_item_helper.PetItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.PetItem.getPetName (Runtime class dictionary)
- gui.pet_system.pet_item_helper.PetItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.PetItem.getPetsConfig (Runtime class dictionary)
- gui.pet_system.pet_item_helper.PetItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.PetItem.getIsDefaultNameLocked (Runtime class dictionary)
- gui.pet_system.pet_item_helper.PetItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.PetItem.getActivePetID (Runtime class dictionary)
- gui.pet_system.pet_item_helper.PetItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.PetItem.getCurrentNameId (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_item_helper.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_item_helper.IPetSystemController.petProxy (Runtime property descriptor)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_item_helper.IPetSystemController.commandSender (Runtime property descriptor)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_item_helper.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_item_helper.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.showEventView (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_item_helper.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.buyPet (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_item_helper.IPetSystemController.requester (Runtime property descriptor)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_item_helper.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.IPetSystemController.changePet (Runtime class dictionary)
- gui.pet_system.pet_item_helper.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_item_helper.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.pet_system.pet_item_helper.PromoPetItem - **INHERITS** -> gui.pet_system.pet_item_helper.PetItem (Runtime class __bases__)
- gui.pet_system.pet_item_helper.PromoPetItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.PromoPetItem.getPromoUrl (Runtime class dictionary)
- gui.pet_system.pet_item_helper.PromoPetItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.PromoPetItem.getCurrentNameId (Runtime class dictionary)
- gui.pet_system.pet_item_helper.PromoPetItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.PromoPetItem.getPromoShopUrl (Runtime class dictionary)
- gui.pet_system.pet_item_helper.PromoPetItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.PromoPetItem.getPetBenefits (Runtime class dictionary)
- gui.pet_system.pet_item_helper.PromoPetItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.PromoPetItem.getPetsPromoConfig (Runtime class dictionary)
- gui.pet_system.pet_item_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.pet_system.pet_item_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.pet_system.pet_item_helper.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_PROPERTY** -> gui.pet_system.pet_item_helper.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.update (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.clear (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_PROPERTY** -> gui.pet_system.pet_item_helper.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.pet_system.pet_item_helper.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.pet_system.pet_item_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.pet_system.pet_item_helper.BonusItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_item_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.BonusItem.getBonusName (Runtime class dictionary)
- gui.pet_system.pet_item_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.BonusItem.getAvailableBonuses (Runtime class dictionary)
- gui.pet_system.pet_item_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.BonusItem.getPetBonuses (Runtime class dictionary)
- gui.pet_system.pet_item_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.BonusItem.packBonusModelData (Runtime class dictionary)
- gui.pet_system.pet_item_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.BonusItem.getBonusesPerDay (Runtime class dictionary)
- gui.pet_system.pet_item_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.BonusItem.getAppliedBonusCount (Runtime class dictionary)
- gui.pet_system.pet_item_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.BonusItem.getActiveBonus (Runtime class dictionary)
- gui.pet_system.pet_item_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.BonusItem.getPetBonusConfig (Runtime class dictionary)
- gui.pet_system.pet_item_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.BonusItem.getBonusValue (Runtime class dictionary)
- gui.pet_system.pet_item_helper.BonusItem - **DECLARES_METHOD** -> gui.pet_system.pet_item_helper.BonusItem.getBonusResource (Runtime class dictionary)