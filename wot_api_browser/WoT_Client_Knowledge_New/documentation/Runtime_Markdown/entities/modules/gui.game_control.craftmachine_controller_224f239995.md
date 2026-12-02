# gui.game_control.craftmachine_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.craftmachine_controller
- **Objects:** 133
- **Updated:** 2026-12-02 11:05:16

## Objects

### gui.game_control.craftmachine_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/craftmachine_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BATTLE_MODE_VEH_TAGS_EXCEPT_CLAN", 
    "CraftmachineController", 
    "CraftmachineModulesInfoCtx", 
    "ICraftmachineController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWebController", 
    "MAX_VEHICLE_LEVEL", 
    "REQ_CRITERIA", 
    "WebControllerStates", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "config", 
    "dependency", 
    "logging", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.CraftmachineController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_CraftmachineController__filterEnabledVehiclesCriteria", 
    "_CraftmachineController__hasSuitableVehicles", 
    "_CraftmachineController__itemsCache", 
    "_CraftmachineController__lobbyCtx", 
    "_CraftmachineController__onServerSettingsChange", 
    "_CraftmachineController__suitableVehicleIsAvailable", 
    "_CraftmachineController__updateModulesInfo", 
    "_CraftmachineController__vehicleIsAvailableForBuy", 
    "_CraftmachineController__vehicleIsAvailableForRestore", 
    "_CraftmachineController__webController", 
    "getModuleName", 
    "onAccountBecomePlayer", 
    "onConnected", 
    "onDisconnected"
  ], 
  "bases": [
    "skeletons.gui.game_control.ICraftmachineController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.CraftmachineController._CraftmachineController__filterEnabledVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.CraftmachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.craftmachine_controller.CraftmachineController._CraftmachineController__hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.CraftmachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.craftmachine_controller.CraftmachineController._CraftmachineController__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.CraftmachineController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.craftmachine_controller.CraftmachineController._CraftmachineController__suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.CraftmachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.craftmachine_controller.CraftmachineController._CraftmachineController__updateModulesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.CraftmachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.CraftmachineController._CraftmachineController__vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.CraftmachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.craftmachine_controller.CraftmachineController._CraftmachineController__vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.CraftmachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### gui.game_control.craftmachine_controller.CraftmachineController.getModuleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.CraftmachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.CraftmachineController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.CraftmachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.CraftmachineController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.CraftmachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.CraftmachineController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.CraftmachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.CraftmachineModulesInfoCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRequestType", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.CraftmachineModulesInfoCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.CraftmachineModulesInfoCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.craftmachine_controller.CraftmachineModulesInfoCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.CraftmachineModulesInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.CraftmachineModulesInfoCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.CraftmachineModulesInfoCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.ICraftmachineController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getModuleName"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.ICraftmachineController.getModuleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ICraftmachineController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.craftmachine_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.craftmachine_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.craftmachine_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.craftmachine_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.craftmachine_controller.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.craftmachine_controller.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.craftmachine_controller.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.game_control.craftmachine_controller.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.craftmachine_controller.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.craftmachine_controller.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.craftmachine_controller.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.craftmachine_controller.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.craftmachine_controller.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.craftmachine_controller.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.craftmachine_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.craftmachine_controller.WebControllerStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_AVAILABLE", 
    "STATE_DISABLED", 
    "STATE_NOT_DEFINED", 
    "STATE_ROAMING", 
    "STATE_UNAVAILABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.craftmachine_controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.craftmachine_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.craftmachine_controller.config

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ENABLED", 
    "SECTION_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.craftmachine_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.game_control.craftmachine_controller.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.invalidate (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.addListener (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.stop (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.fini (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.login (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.removeListener (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.getLimits (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_PROPERTY** -> gui.game_control.craftmachine_controller.IWebController.isStarted (Runtime property descriptor)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.start (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.init (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.changeState (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.getStateID (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.game_control.craftmachine_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.craftmachine_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.craftmachine_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.craftmachine_controller.ICraftmachineController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.craftmachine_controller.ICraftmachineController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ICraftmachineController.getModuleName (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.craftmachine_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.craftmachine_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.craftmachine_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.craftmachine_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.craftmachine_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.craftmachine_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.craftmachine_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.craftmachine_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.craftmachine_controller.CraftmachineModulesInfoCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.game_control.craftmachine_controller.CraftmachineModulesInfoCtx - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.CraftmachineModulesInfoCtx.getRequestType (Runtime class dictionary)
- gui.game_control.craftmachine_controller.CraftmachineModulesInfoCtx - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.CraftmachineModulesInfoCtx.isClanSyncRequired (Runtime class dictionary)
- gui.game_control.craftmachine_controller.CraftmachineModulesInfoCtx - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.CraftmachineModulesInfoCtx.isCaching (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.game_control.craftmachine_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.game_control.craftmachine_controller.CraftmachineController - **INHERITS** -> skeletons.gui.game_control.ICraftmachineController (Runtime class __bases__)
- gui.game_control.craftmachine_controller.CraftmachineController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.CraftmachineController._CraftmachineController__vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.game_control.craftmachine_controller.CraftmachineController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.CraftmachineController.getModuleName (Runtime class dictionary)
- gui.game_control.craftmachine_controller.CraftmachineController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.CraftmachineController._CraftmachineController__onServerSettingsChange (Runtime class dictionary)
- gui.game_control.craftmachine_controller.CraftmachineController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.CraftmachineController.onDisconnected (Runtime class dictionary)
- gui.game_control.craftmachine_controller.CraftmachineController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.CraftmachineController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.craftmachine_controller.CraftmachineController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.CraftmachineController.onConnected (Runtime class dictionary)
- gui.game_control.craftmachine_controller.CraftmachineController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.CraftmachineController._CraftmachineController__suitableVehicleIsAvailable (Runtime class dictionary)
- gui.game_control.craftmachine_controller.CraftmachineController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.CraftmachineController._CraftmachineController__updateModulesInfo (Runtime class dictionary)
- gui.game_control.craftmachine_controller.CraftmachineController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.CraftmachineController._CraftmachineController__filterEnabledVehiclesCriteria (Runtime class dictionary)
- gui.game_control.craftmachine_controller.CraftmachineController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.CraftmachineController._CraftmachineController__vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.game_control.craftmachine_controller.CraftmachineController - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.CraftmachineController._CraftmachineController__hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.craftmachine_controller.WebControllerStates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.craftmachine_controller.config - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.craftmachine_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.craftmachine_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.craftmachine_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.craftmachine_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.craftmachine_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)