# gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers
- **Objects:** 114
- **Updated:** 2026-12-02 11:02:03

## Objects

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/inventory_cm_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BattleBoostersCMHandler", 
    "CMLabel", 
    "CM_BUY_COLOR", 
    "ContextMenu", 
    "DemountKitsCMHandler", 
    "EquipmentCMHandler", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ILobbyContext", 
    "ItemsActionsFactory", 
    "MentoringLicensesCMHandler", 
    "ModulesShellsCMHandler", 
    "ModulesShellsNoSaleCMHandler", 
    "OptionalDeviceCMHandler", 
    "OptionalModernizedDeviceCMHandler", 
    "RecertificationFormsCMHandler", 
    "SequenceIDGenerator", 
    "UNDEFINED_ITEM_CD", 
    "_ArmingCMHandler", 
    "_ORIGIN", 
    "_SOURCE", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "option", 
    "shared_events", 
    "shop", 
    "showBattleBoosterSellDialog", 
    "showSellDialog"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleBoostersCMHandler__sqGen", 
    "_getOptionCustomData", 
    "_initFlashValues", 
    "_isVisible", 
    "_itemsCache", 
    "buy", 
    "sell", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler.buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler.sell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.CMLabel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTIVATE", 
    "ADD_TO_COMPARE", 
    "BUY", 
    "BUY_MORE", 
    "CONVERT_BLUEPRINT", 
    "CONVERT_BLUEPRINT_MAX", 
    "DECONSTRUCT", 
    "EXCHANGE", 
    "GO_TO_COLLECTION", 
    "INFORMATION", 
    "NATION_CHANGE", 
    "PREVIEW", 
    "PREVIEW_CUSTOMIZATION", 
    "REMOVE", 
    "RESTORE", 
    "SALE_OPTION", 
    "SELL", 
    "SHOW_BLUEPRINT", 
    "SHOW_IN_HANGAR", 
    "STATS", 
    "UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.CM_BUY_COLOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

13347959

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_generateOptions", 
    "_getOptionCustomData", 
    "_initFlashValues", 
    "_isVisible", 
    "_makeOption"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu._makeOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_DemountKitsCMHandler__sqGen", 
    "_getOptionCustomData", 
    "buy", 
    "sell", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler.buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler.sell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getHighlightedLabels", 
    "_getOptionCustomData", 
    "_initFlashValues", 
    "buy"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler._getHighlightedLabels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler.buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_MentoringLicensesCMHandler__sqGen", 
    "_getOptionCustomData", 
    "buy", 
    "sell", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler.buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler.sell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ModulesShellsCMHandler__sqGen", 
    "_getOptionCustomData", 
    "_itemsCache", 
    "sell", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsCMHandler._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsCMHandler.sell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsCMHandler.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsNoSaleCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getOptionCustomData", 
    "_itemsCache", 
    "_sqGen", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsNoSaleCMHandler._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsNoSaleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsNoSaleCMHandler.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsNoSaleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OptionalDeviceCMHandler__lobbyContext", 
    "_generateOptions", 
    "_getHighlightedLabels", 
    "buy", 
    "upgrade"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler._getHighlightedLabels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler.buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler.upgrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalModernizedDeviceCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getOptionCustomData", 
    "_itemsCache", 
    "sell"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalModernizedDeviceCMHandler._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalModernizedDeviceCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalModernizedDeviceCMHandler.sell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalModernizedDeviceCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_RecertificationFormsCMHandler__sqGen", 
    "_getOptionCustomData", 
    "buy", 
    "sell", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler.buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler.sell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.UNDEFINED_ITEM_CD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_generateOptions", 
    "_getHighlightedLabels", 
    "_getOptionCustomData", 
    "_itemsCache", 
    "_sqGen", 
    "buy", 
    "sell", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler._getHighlightedLabels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler.buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler.sell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ORIGIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

storage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._SOURCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

external

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.option

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (order, label)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.showBattleBoosterSellDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.showSellDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers - **IMPORTS** -> gui.shop (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler.sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler.buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.DemountKitsCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsNoSaleCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsNoSaleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsNoSaleCMHandler.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsNoSaleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsNoSaleCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.CMLabel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler.sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler.buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.RecertificationFormsCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler.upgrade (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler._getHighlightedLabels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler.buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler.buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler._getHighlightedLabels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.EquipmentCMHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu - **INHERITS** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu._makeOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalModernizedDeviceCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalDeviceCMHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalModernizedDeviceCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalModernizedDeviceCMHandler.sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalModernizedDeviceCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.OptionalModernizedDeviceCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler.sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler.buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.MentoringLicensesCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsCMHandler.sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsCMHandler.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.ModulesShellsCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler.sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler.buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler._getHighlightedLabels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers._ArmingCMHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler.sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers.BattleBoostersCMHandler.buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_cm_handlers - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)