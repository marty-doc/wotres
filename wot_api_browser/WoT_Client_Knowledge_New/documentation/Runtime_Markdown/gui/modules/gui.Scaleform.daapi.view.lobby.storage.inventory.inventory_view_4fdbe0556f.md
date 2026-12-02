# gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view
- **Objects:** 130
- **Updated:** 2026-12-02 11:02:04

## Objects

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/inventory_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS_ORDER_INDICES", 
    "ILobbyContext", 
    "IN_GROUP_SORT_KEYS", 
    "IStorageNovelty", 
    "InventoryCategoryStorageView", 
    "InventoryCategoryView", 
    "R", 
    "REQ_CRITERIA", 
    "RegularInventoryCategoryTabView", 
    "STORAGE_CONSTANTS", 
    "StorageCategoryStorageViewMeta", 
    "SwitchState", 
    "TABS_SORT_ORDER", 
    "VERSION", 
    "_OPT_DEVICE_TYPE_ORDER", 
    "_TABS_DATA", 
    "_TABS_ITEM_TYPES", 
    "_crewBookSortKey", 
    "_defaultInGroupSortKey", 
    "_getDeviceCategoriesOrder", 
    "_getTabDataIndexById", 
    "_gunsSortKey", 
    "_optionalDevicesSortKey", 
    "_shellsSortKey", 
    "absolute_import", 
    "backport", 
    "copy", 
    "crewBookOrderKey", 
    "dependency", 
    "showSellDialog", 
    "storage_helpers"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.IStorageNovelty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.INovelty"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_InventoryCategoryStorageView__storageNovelty", 
    "_destroy", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_updateTabCounters", 
    "getTabsData", 
    "onOpenTab", 
    "setActiveState", 
    "setActiveTab"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView._updateTabCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView.getTabsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView.onOpenTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView.setActiveState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView.setActiveTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_buildItems", 
    "_dispose", 
    "_getInvVehicleCriteria", 
    "_getItemList", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "_getItemTypeIDs", 
    "_getRequestCriteria", 
    "_getVO", 
    "_getVoList", 
    "_inventoryUpdatesCallback", 
    "_populate", 
    "_update", 
    "containItemType", 
    "scrolledToBottom"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._buildItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getInvVehicleCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getItemList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getItemTypeIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getRequestCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invVehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getVoList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._inventoryUpdatesCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView.containItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView.scrolledToBottom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_RegularInventoryCategoryTabView__lobbyContext", 
    "_RegularInventoryCategoryTabView__onCacheResync", 
    "_dispose", 
    "_getItemList", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "_getRequestCriteria", 
    "_getVO", 
    "_populate", 
    "_sellItems", 
    "setTabId"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._RegularInventoryCategoryTabView__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getItemList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getRequestCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invVehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._sellItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView.setTabId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.STORAGE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setTabCounterS", 
    "as_setTabsDataS", 
    "onOpenTab", 
    "setActiveState"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta.as_setTabCounterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionIdx, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta.as_setTabsDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta.onOpenTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta.setActiveState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.SwitchState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.SwitchState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.SwitchState"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view._crewBookSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view._defaultInGroupSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view._getDeviceCategoriesOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (optDevice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view._getTabDataIndexById

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tabID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view._gunsSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view._optionalDevicesSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view._shellsSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.crewBookOrderKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.showSellDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._RegularInventoryCategoryTabView__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._sellItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getItemList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getItemSortKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView.setTabId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getRequestCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta.as_setTabCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta.as_setTabsDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta.onOpenTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.SwitchState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.SwitchState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.SwitchState._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.STORAGE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView - **INHERITS** -> gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView.getTabsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView.onOpenTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView.setActiveTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView._destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView._updateTabCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.IStorageNovelty - **INHERITS** -> skeletons.gui.INovelty (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView.scrolledToBottom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getItemTypeIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._buildItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getItemList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView.containItemType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getItemSortKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getInvVehicleCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._inventoryUpdatesCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getVoList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getRequestCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)