# gui.impl.lobby.pet_system.pet_storage_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.pet_system.pet_storage_view
- **Objects:** 285
- **Updated:** 2026-12-02 11:13:01

## Objects

### gui.impl.lobby.pet_system.pet_storage_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/pet_system/pet_storage_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "BonusItem", 
    "BonusNameToPromoStr", 
    "EVENT_BUS_SCOPE", 
    "ILobbyContext", 
    "IPetSystemController", 
    "MODEL_STATE_MAPPING", 
    "PetCardModel", 
    "PetItem", 
    "PetNameModel", 
    "PetStateBehavior", 
    "PetStorageView", 
    "PetStorageViewModel", 
    "PetStorageViewWindow", 
    "PetUISettings", 
    "PromoPetItem", 
    "PromoSource", 
    "R", 
    "STATE_MAPPING", 
    "SelectActivePetProcessor", 
    "SelectPetActiveBonusProcessor", 
    "SelectPetNameProcessor", 
    "SelectPetStateProcessor", 
    "SynergyItem", 
    "SynergyStateEnum", 
    "SynergyTooltip", 
    "URLMacros", 
    "ViewComponent", 
    "VisibilityStateEnum", 
    "WindowFlags", 
    "WindowImpl", 
    "_logger", 
    "adisp_process", 
    "chain", 
    "collectDynamicPetPromoInfoPresenters", 
    "dependency", 
    "events_constants", 
    "fillStringsArray", 
    "first", 
    "g_eventBus", 
    "logging", 
    "pet_constants", 
    "showHangar", 
    "showMissions", 
    "showPetInfoPage", 
    "showShop"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem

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

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getActiveBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getAppliedBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getBonusResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getBonusesPerDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getPetBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getPetBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.packBonusModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusIDs, bonusModelsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController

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

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getBonusName", 
    "getBonusValue", 
    "getIsMaxSynergyLevel", 
    "getIsNew", 
    "getPetID", 
    "getPetNameID", 
    "setBonusName", 
    "setBonusValue", 
    "setIsMaxSynergyLevel", 
    "setIsNew", 
    "setPetID", 
    "setPetNameID"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getIsMaxSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getPetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getPetNameID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setIsMaxSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setPetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setPetNameID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetItem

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

### gui.impl.lobby.pet_system.pet_storage_view.PetItem.getActivePetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetItem.getCurrentNameId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetItem.getDefaultNameId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetItem.getIsDefaultNameLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetItem.getPetBreed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetItem.getPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetItem.getPetType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetItem.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_storage_view.PetNameModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsNew", 
    "getPetNameID", 
    "setIsNew", 
    "setPetNameID"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetNameModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetNameModel.getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetNameModel.getPetNameID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetNameModel.setIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetNameModel.setPetNameID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStateBehavior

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_PetStorageView__getSynergyState", 
    "_PetStorageView__markPromoAsSeen", 
    "_PetStorageView__onBonusSelect", 
    "_PetStorageView__onCardSelect", 
    "_PetStorageView__onClose", 
    "_PetStorageView__onPetSelect", 
    "_PetStorageView__onServerSettingsChanged", 
    "_PetStorageView__onToGameView", 
    "_PetStorageView__onToPurchase", 
    "_PetStorageView__onUpdateActivePet", 
    "_PetStorageView__onUpdateSynergy", 
    "_PetStorageView__onUpdateUnlockedPetsIDs", 
    "_PetStorageView__openInfoPage", 
    "_PetStorageView__petController", 
    "_PetStorageView__setActivePet", 
    "_PetStorageView__setNames", 
    "_PetStorageView__sortNames", 
    "_PetStorageView__tryToShowEvent", 
    "_PetStorageView__update", 
    "_PetStorageView__updateBonusCount", 
    "_PetStorageView__updateBonuses", 
    "_PetStorageView__updateCards", 
    "_PetStorageView__updateNameList", 
    "_PetStorageView__updatePetData", 
    "_PetStorageView__updatePetName", 
    "_PetStorageView__updateSeenNames", 
    "_PetStorageView__updateStateBehavior", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "closeWindow", 
    "createToolTipContent", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__getSynergyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__markPromoAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petId, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onBonusSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onCardSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onPetSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onToGameView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onToPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onUpdateActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onUpdateSynergy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onUpdateUnlockedPetsIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__openInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__setActivePet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__setNames

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__sortNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nameIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__tryToShowEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateNameList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updatePetData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updatePetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateSeenNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView.closeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "_initialize", 
    "getActivePetID", 
    "getBonuses", 
    "getBonusesType", 
    "getBreedName", 
    "getCards", 
    "getCardsType", 
    "getCurrentCount", 
    "getHasNewNames", 
    "getHasUniqueName", 
    "getIsPetSelected", 
    "getIsUnsuitableMode", 
    "getPetID", 
    "getPetNameID", 
    "getPetNames", 
    "getPetNamesType", 
    "getPetType", 
    "getPromotionModelType", 
    "getSelectedBonus", 
    "getSynergyState", 
    "getTotalCount", 
    "getVisibilityState", 
    "onBonusSelect", 
    "onCardSelect", 
    "onClose", 
    "onCloseNameSelection", 
    "onInfoPageOpen", 
    "onPetSelect", 
    "onSaveName", 
    "onSaveVisibility", 
    "promotionModel", 
    "setActivePetID", 
    "setBonuses", 
    "setBreedName", 
    "setCards", 
    "setCurrentCount", 
    "setHasNewNames", 
    "setHasUniqueName", 
    "setIsPetSelected", 
    "setIsUnsuitableMode", 
    "setPetID", 
    "setPetNameID", 
    "setPetNames", 
    "setPetType", 
    "setSelectedBonus", 
    "setSynergyState", 
    "setTotalCount", 
    "setVisibilityState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getActivePetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getBreedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getCardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getCurrentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getHasNewNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getHasUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getIsPetSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getIsUnsuitableMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetNameID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetNamesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPromotionModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getSelectedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getSynergyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getVisibilityState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Detection and Visibility, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.promotionModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setActivePetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setBreedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setCurrentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setHasNewNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setHasUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setIsPetSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setIsUnsuitableMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setPetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setPetNameID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setPetNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setPetType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setSelectedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setSynergyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setVisibilityState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Detection and Visibility, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_getSetting", 
    "_setSetting", 
    "addSeenPromoPetID", 
    "getLastSeenSynergyLevel", 
    "getSeenInStoragePetIDs", 
    "getSeenPetNameIDs", 
    "getSeenPromoPetIDs", 
    "setLastSeenSynergyLevel", 
    "setSeenInStoragePetIDs", 
    "setSeenPetNameIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings._getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings._setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.addSeenPromoPetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, seenPetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.getLastSeenSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.getSeenInStoragePetIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.getSeenPetNameIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.getSeenPromoPetIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.setLastSeenSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.setSeenInStoragePetIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, seenPetIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.setSeenPetNameIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, seenPetNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getCurrentNameId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getPetBenefits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getPromoShopUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getPromoUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.PromoSource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "QUEST_PROGRESSION", 
    "SHOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.R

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

### gui.impl.lobby.pet_system.pet_storage_view.SelectActivePetProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables

### gui.impl.lobby.pet_system.pet_storage_view.SelectActivePetProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SelectActivePetProcessor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.pet_system.pet_storage_view.SelectPetActiveBonusProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables

### gui.impl.lobby.pet_system.pet_storage_view.SelectPetActiveBonusProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SelectPetActiveBonusProcessor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.pet_system.pet_storage_view.SelectPetNameProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables

### gui.impl.lobby.pet_system.pet_storage_view.SelectPetNameProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SelectPetNameProcessor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.pet_system.pet_storage_view.SelectPetStateProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables

### gui.impl.lobby.pet_system.pet_storage_view.SelectPetStateProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SelectPetStateProcessor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.pet_system.pet_storage_view.SynergyItem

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.getSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.getSynergyLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.getSynergyPoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.getSynergyProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.isFirstClickSynergyAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.isMaxSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.SynergyStateEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COMPLETE", 
    "INCOMPLETE", 
    "UPDATEDRECENTLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.SynergyStateEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyStateEnum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.URLMacros

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.URLMacros"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.URLMacros"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.URLMacros"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.URLMacros"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.URLMacros"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent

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

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.VisibilityStateEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ALWAYS", 
    "DISABLEANIMATION", 
    "ONLYINTOPETPLACE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.VisibilityStateEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.VisibilityStateEnum"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables

### gui.impl.lobby.pet_system.pet_storage_view.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.chain"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.chain"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.collectDynamicPetPromoInfoPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.fillStringsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (strings, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.showMissions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tab=, missionID=, groupID=, marathonPrefix=, anchor=, showDetails=True, subTab=, questId=, challengeID=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.showPetInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.pet_storage_view.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

## Relationships

- gui.impl.lobby.pet_system.pet_storage_view - **IMPORTS** -> pet_system_common.pet_constants (Runtime module namespace reference)
- gui.impl.lobby.pet_system.pet_storage_view.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.URLMacros.parse (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.URLMacros.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.URLMacros.hasMarcos (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.URLMacros._replace (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setHasUniqueName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setSelectedBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetNamesType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setIsUnsuitableMode (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getSynergyState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setPetNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getCardsType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setHasNewNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getCurrentCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPromotionModelType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setBreedName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.promotionModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getBreedName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getSelectedBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setSynergyState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setCurrentCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getHasUniqueName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getCards (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getHasNewNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getTotalCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getIsPetSelected (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getVisibilityState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setCards (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getIsUnsuitableMode (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getActivePetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setPetType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setIsPetSelected (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setTotalCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setActivePetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setVisibilityState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SelectPetNameProcessor - **INHERITS** -> gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.SelectPetNameProcessor - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.SelectPetNameProcessor._request (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.chain - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.chain.from_iterable (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.chain - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.chain.next (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.VisibilityStateEnum - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.VisibilityStateEnum - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.VisibilityStateEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStateBehavior - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.SelectActivePetProcessor - **INHERITS** -> gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.SelectActivePetProcessor - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.SelectActivePetProcessor._request (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem - **INHERITS** -> gui.pet_system.pet_item_helper.PetItem (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getPromoUrl (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getCurrentNameId (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getPromoShopUrl (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getPetBenefits (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getPetsPromoConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.SelectPetStateProcessor - **INHERITS** -> gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.SelectPetStateProcessor - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.SelectPetStateProcessor._request (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.petProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.commandSender (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.showEventView (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.buyPet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.requester (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.changePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PromoSource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getBonusName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getAvailableBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getPetBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.BonusItem.packBonusModelData (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getBonusesPerDay (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getAppliedBonusCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getActiveBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getPetBonusConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getBonusValue (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getBonusResource (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._getListeners (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__update (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__setActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView.viewModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateBonusCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__sortNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onUpdateSynergy (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__openInfoPage (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateNameList (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onPetSelect (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView.closeWindow (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__setNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onClose (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateSeenNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__tryToShowEvent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onCardSelect (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updatePetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onToPurchase (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onUpdateActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onToGameView (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__getSynergyState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__markPromoAsSeen (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateCards (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updatePetData (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onBonusSelect (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onUpdateUnlockedPetsIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SelectPetActiveBonusProcessor - **INHERITS** -> gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.SelectPetActiveBonusProcessor - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.SelectPetActiveBonusProcessor._request (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.PetNameModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.PetNameModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetNameModel.setIsNew (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetNameModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetNameModel.setPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetNameModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetNameModel.getIsNew (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetNameModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetNameModel._initialize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetNameModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetNameModel.getPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.pet_system.pet_storage_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetItem.getPetBreed (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetItem.getDefaultNameId (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetItem.getPetType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetItem.getPetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetItem.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetItem.getIsDefaultNameLocked (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetItem.getActivePetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetItem.getCurrentNameId (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyStateEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyStateEnum - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.SynergyStateEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetUISettings._setSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.getSeenPetNameIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.setSeenInStoragePetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.setSeenPetNameIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetUISettings._getSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.getLastSeenSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.getSeenPromoPetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.getSeenInStoragePetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.setLastSeenSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.addSeenPromoPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.isFirstClickSynergyAvailable (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.getSynergyProgression (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.getSynergyLevels (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.getSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.getSynergyPoints (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.isMaxSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getBonusName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getIsMaxSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setIsMaxSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setBonusValue (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getIsNew (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setBonusName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setIsNew (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getBonusValue (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_storage_view.PetCardModel._initialize (Runtime class dictionary)