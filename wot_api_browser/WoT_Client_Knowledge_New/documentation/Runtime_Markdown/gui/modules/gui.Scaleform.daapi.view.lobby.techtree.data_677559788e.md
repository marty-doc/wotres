# gui.Scaleform.daapi.view.lobby.techtree.data

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.techtree.data
- **Objects:** 291
- **Updated:** 2026-12-02 11:02:14

## Objects

### gui.Scaleform.daapi.view.lobby.techtree.data

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "DEFAULT_UNLOCK_PROPS", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "ITEM_TYPE_NAMES", 
    "ITradeInController", 
    "LUI_RULES", 
    "MAX_PATH_LIMIT", 
    "ModuleDependencies", 
    "NODE_STATE", 
    "NODE_STATE_FLAGS", 
    "NationTreeData", 
    "REQ_CRITERIA", 
    "RESEARCH_ITEMS", 
    "ResearchItemsData", 
    "SelectedNation", 
    "SoftException", 
    "UnlockProps", 
    "UnlockStats", 
    "_BaseDumper", 
    "_ItemsData", 
    "_checkCollectibleEnabled", 
    "_logger", 
    "absolute_import", 
    "canBuyGoldForItemThroughWeb", 
    "chain", 
    "choice", 
    "dependency", 
    "g_currentVehicle", 
    "g_techTreeDP", 
    "getInstalledModulesCDs", 
    "getTypeOfCD", 
    "lfilter", 
    "lmap", 
    "logging", 
    "nodes", 
    "prbDispatcherProperty", 
    "typing", 
    "vehicles_core", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.DEFAULT_UNLOCK_PROPS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "parentID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "unlockIdx", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "xpCost", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "required", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "discount", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "xpFullCost", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "addTradeInPriceIfNeeded", 
    "getAllPossibleVehiclesToBuy", 
    "getAllPossibleVehiclesToSell", 
    "getConfig", 
    "getExpirationTime", 
    "getPossibleVehiclesToBuy", 
    "getSelectedVehicleToBuy", 
    "getSelectedVehicleToSell", 
    "getTradeInDiscounts", 
    "getTradeInPrice", 
    "getVehiclesToBuy", 
    "getVehiclesToSell", 
    "hasAvailableOffer", 
    "isEnabled", 
    "selectVehicleToBuy", 
    "selectVehicleToSell", 
    "validatePossibleVehicleToBuy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.addTradeInPriceIfNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getAllPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getAllPossibleVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getSelectedVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getSelectedVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getTradeInDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getTradeInPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToSell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToBuy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.hasAvailableOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.selectVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.selectVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.validatePossibleVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.MAX_PATH_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ModuleDependencies__addConflicted", 
    "_ModuleDependencies__conflictedModulesCD", 
    "_ModuleDependencies__getSuitableModulesForGun", 
    "_ModuleDependencies__hasConflicted", 
    "_ModuleDependencies__initConflictedList", 
    "_ModuleDependencies__stockModules", 
    "_getModule", 
    "_installModule", 
    "clearConflictedModules", 
    "dispose", 
    "getConflictedModules", 
    "getSuitableChassis", 
    "hasConflicted", 
    "updateConflicted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._ModuleDependencies__addConflicted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleTypeID, moduleCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._ModuleDependencies__getSuitableModulesForGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIntCD, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._ModuleDependencies__initConflictedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._getModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._installModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.clearConflictedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.getConflictedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.getSuitableChassis

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.hasConflicted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.updateConflicted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleId, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "canTradeIn", 
    "canTradeOff", 
    "change2Unlocked", 
    "changeLast2Buy", 
    "hasBlueprints", 
    "inInventory", 
    "isActionVehicle", 
    "isAnnouncement", 
    "isAvailable2Buy", 
    "isAvailable2Sell", 
    "isAvailable2Unlock", 
    "isBuyForCredits", 
    "isBuyForGold", 
    "isCollectible", 
    "isCollectibleActionVehicle", 
    "isInstalled", 
    "isNext2Unlock", 
    "isPremium", 
    "isRentAvailable", 
    "isRentalOver", 
    "isRestoreAvailable", 
    "isUnlocked", 
    "isVehicleCanBeChanged", 
    "isWasInBattle", 
    "printStates", 
    "remove", 
    "removeIfHas", 
    "setNext2Unlock"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.addIfNot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.canTradeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.canTradeOff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.change2Unlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.changeLast2Buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, isLast2Buy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.hasBlueprints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.inInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isActionVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isAnnouncement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isAvailable2Buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isAvailable2Sell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isAvailable2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isBuyForCredits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isBuyForGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isCollectible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isCollectibleActionVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isNext2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isRentAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isRentalOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isVehicleCanBeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isWasInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.printStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.removeIfHas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.setNext2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "ACTION", 
    "ANNOUNCEMENT", 
    "AUTO_UNLOCKED", 
    "BLUEPRINT", 
    "CAN_SELL", 
    "CAN_TRADE_IN", 
    "CAN_TRADE_OFF", 
    "COLLECTIBLE", 
    "COLLECTIBLE_ACTION", 
    "DASHED", 
    "ELITE", 
    "ENOUGH_MONEY", 
    "ENOUGH_XP", 
    "HAS_TECH_TREE_EVENT", 
    "INSTALLED", 
    "IN_INVENTORY", 
    "LAST_2_BUY", 
    "LOCKED", 
    "NEXT_2_UNLOCK", 
    "NOT_CLICKABLE", 
    "PREMIUM", 
    "PURCHASE_DISABLED", 
    "RENT_AVAILABLE", 
    "RESTORE_AVAILABLE", 
    "SELECTED", 
    "TECH_TREE_EVENT_DISCOUNT_ONLY", 
    "UNLOCKED", 
    "VEHICLE_CAN_BE_CHANGED", 
    "VEHICLE_IN_RENT", 
    "VEHICLE_RENTAL_IS_OVER", 
    "WAS_IN_BATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_NationTreeData__isInInventory", 
    "_canSell", 
    "_change2Unlocked", 
    "_change2UnlockedByCD", 
    "_changeNext2Unlock", 
    "_changePreviouslyUnlockedByCD", 
    "_findActionNode", 
    "_findSelectedNode", 
    "_makeAnnouncementNode", 
    "_makeRealExposedNode", 
    "_needLast2BuyFlag", 
    "clear", 
    "getRootItem", 
    "invalidateUnlocks", 
    "invalidateXpCosts", 
    "load"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._NationTreeData__isInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._canSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._change2Unlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._change2UnlockedByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._changeNext2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD, unlockProps, unlockStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._changePreviouslyUnlockedByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._findActionNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._findSelectedNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._makeAnnouncementNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (node, displayInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._makeRealExposedNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node, guiItem, unlockStats, displayInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._needLast2BuyFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.getRootItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.invalidateUnlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.invalidateXpCosts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_ResearchItemsData__fixLevel", 
    "_ResearchItemsData__fixPath", 
    "_addTopNode", 
    "_canSell", 
    "_findNext2UnlockItems", 
    "_getAnnouncementData", 
    "_getNewCost", 
    "_getNodeData", 
    "_getNodesToInvalidate", 
    "_getRootUnlocksDescrs", 
    "_itemsCache", 
    "_loadAnnouncement", 
    "_loadAutoUnlockItems", 
    "_loadItems", 
    "_loadRoot", 
    "_loadTopLevel", 
    "_mayObtainForMoney", 
    "_moduleInstaller", 
    "_needLast2BuyFlag", 
    "_rootCD", 
    "_setModuleInstaller", 
    "clear", 
    "clearRootCD", 
    "getNationID", 
    "getRootCD", 
    "getRootItem", 
    "getRootNode", 
    "getTopLevel", 
    "getTopLevelByItemCD", 
    "getUrgentIds", 
    "invalidateHovered", 
    "invalidateInstalled", 
    "invalidateItem", 
    "invalidateUnlocks", 
    "invalidateVehicleCollectorState", 
    "isInstallItemsEnabled", 
    "isRedrawNodes", 
    "load", 
    "setRootCD"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._ResearchItemsData__fixLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, path, maxPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._ResearchItemsData__fixPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._addTopNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._canSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._findNext2UnlockItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodes_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getAnnouncementData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD, path, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getNewCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, level, oldCost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getNodeData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getNodesToInvalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getRootUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadAnnouncement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadAutoUnlockItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem, unlockStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem, unlockStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem, unlockStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadTopLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem, unlockStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._mayObtainForMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._needLast2BuyFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._setModuleInstaller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.clearRootCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getNationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getRootCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getRootItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getRootNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getTopLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getTopLevelByItemCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getUrgentIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateUnlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateVehicleCollectorState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.isInstallItemsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.isRedrawNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.setRootCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SelectedNation__index", 
    "byDefault", 
    "clear", 
    "getIndex", 
    "getName", 
    "select"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.byDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.UnlockProps

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "makeTuple"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.UnlockProps.makeTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.UnlockProps"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehTotalXP", 
    "getVehXP", 
    "isSeqUnlocked", 
    "isUnlocked"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats.getVehTotalXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats.getVehXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats.isSeqUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seq)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_cache", 
    "_vClassInfo", 
    "clear", 
    "dump"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper.dump

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "_addNode", 
    "_addStateFlag", 
    "_canSell", 
    "_change2LastToBuy", 
    "_change2Unlocked", 
    "_checkBuyingActionState", 
    "_checkCollectibleActionState", 
    "_checkExpiredRent", 
    "_checkMoney", 
    "_checkRentableState", 
    "_checkRestoreState", 
    "_checkTechTreeEvents", 
    "_checkTradeInState", 
    "_getBlueprintsProps", 
    "_getNodesToInvalidate", 
    "_getNodesWereInBattle", 
    "_invalidateMoney", 
    "_invalidateXP", 
    "_isLastUnlocked", 
    "_isVehicleCanBeChanged", 
    "_mayObtainForMoney", 
    "_needLast2BuyFlag", 
    "clear", 
    "dump", 
    "getInventoryVehicles", 
    "getItem", 
    "getNodeByItemCD", 
    "getNodes", 
    "getRootItem", 
    "getUnlockStats", 
    "getVehicleCDs", 
    "invalidateBlueprints", 
    "invalidateCredits", 
    "invalidateDiscounts", 
    "invalidateElites", 
    "invalidateFreeXP", 
    "invalidateGold", 
    "invalidateInventory", 
    "invalidateLocks", 
    "invalidatePrbState", 
    "invalidateRestore", 
    "invalidateVTypeXP", 
    "isHasVehicles", 
    "limitedUIController", 
    "prbDispatcher", 
    "tradeIn"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._addNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._addStateFlag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._canSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._change2LastToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._change2Unlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkBuyingActionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkCollectibleActionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkExpiredRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkRestoreState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkTechTreeEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, guiItem, unlockProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkTradeInState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._getBlueprintsProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._getNodesToInvalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._getNodesWereInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._invalidateMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodes_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._invalidateXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodes_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._isLastUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._isVehicleCanBeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._mayObtainForMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._needLast2BuyFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.dump

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getInventoryVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getNodeByItemCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getRootItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getUnlockStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getVehicleCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateBlueprints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blueprints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateCredits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discountTargets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateElites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elites)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateFreeXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateLocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, locks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidatePrbState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateVTypeXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.isHasVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._checkCollectibleEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.data._logger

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

### gui.Scaleform.daapi.view.lobby.techtree.data.canBuyGoldForItemThroughWeb

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.data.chain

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

### gui.Scaleform.daapi.view.lobby.techtree.data.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.chain"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.chain"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.choice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self, seq)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.data.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.getInstalledModulesCDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.data.getTypeOfCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.data.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.data.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.data.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.data.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper.dump (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE_FLAGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._NationTreeData__isInInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.invalidateUnlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._makeAnnouncementNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._canSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._changeNext2Unlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._needLast2BuyFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._findSelectedNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._findActionNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._makeRealExposedNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._change2Unlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._change2UnlockedByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.invalidateXpCosts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.getRootItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._changePreviouslyUnlockedByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.chain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.chain.from_iterable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.chain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.chain.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.techtree.data - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.techtree.nodes (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.isInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.version (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.UnlockProps - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.UnlockProps - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.UnlockProps.makeTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.data - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.techtree.data - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats.getVehXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats.getVehTotalXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats.isSeqUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats.isUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._ModuleDependencies__initConflictedList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._getModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.hasConflicted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.getSuitableChassis (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._ModuleDependencies__getSuitableModulesForGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._ModuleDependencies__addConflicted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._installModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.updateConflicted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.clearConflictedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.getConflictedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.techtree.data - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.getIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.byDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.inInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isActionVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isNext2Unlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isRentAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isBuyForGold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isPremium (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.canTradeIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.removeIfHas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.addIfNot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.setNext2Unlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isCollectible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.printStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isAvailable2Sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.change2Unlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isWasInBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isBuyForCredits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isAvailable2Unlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.canTradeOff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.hasBlueprints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isVehicleCanBeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isAvailable2Buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isCollectibleActionVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isRentalOver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.changeLast2Buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isAnnouncement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._addNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkBuyingActionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.dump (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._canSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._getNodesWereInBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._invalidateXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateLocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getNodes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkExpiredRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateFreeXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkTechTreeEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getNodeByItemCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._change2Unlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkTradeInState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateCredits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateBlueprints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._change2LastToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getRootItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getInventoryVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._needLast2BuyFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._getBlueprintsProps (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.isHasVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._invalidateMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateGold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateVTypeXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._addStateFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._isLastUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getUnlockStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._getNodesToInvalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidatePrbState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._mayObtainForMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkRestoreState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateElites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._isVehicleCanBeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getVehicleCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkCollectibleActionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._setModuleInstaller (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getUrgentIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateVehicleCollectorState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._ResearchItemsData__fixLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getNodesToInvalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.isRedrawNodes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadAutoUnlockItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.clearRootCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getNewCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadTopLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getTopLevelByItemCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._canSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getRootItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getRootCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._needLast2BuyFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateUnlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.isInstallItemsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadAnnouncement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getNationID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getRootUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._findNext2UnlockItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getNodeData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getAnnouncementData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.setRootCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._ResearchItemsData__fixPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._mayObtainForMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getRootNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getTopLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadRoot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._addTopNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)