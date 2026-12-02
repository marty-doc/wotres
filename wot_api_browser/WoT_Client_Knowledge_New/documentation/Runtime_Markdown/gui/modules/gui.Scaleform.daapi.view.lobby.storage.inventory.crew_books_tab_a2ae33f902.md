# gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab
- **Objects:** 241
- **Updated:** 2026-12-02 11:02:02

## Objects

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/crew_books_tab.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "CREW_BOOK_RARITY", 
    "CrewBooksTabView", 
    "FiltrableInventoryCategoryByNationTabView", 
    "GUI_ITEM_TYPE", 
    "ILobbyContext", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "TOOLTIPS", 
    "_CrewBooksFilterBit", 
    "_TYPE_FILTER_ITEMS", 
    "_TYPE_ID_BIT_TO_TYPE_ID_MAP", 
    "absolute_import", 
    "dependency", 
    "makeTooltip", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CREW_BOOK_RARITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL_TYPES", 
    "CREW_COMMON", 
    "CREW_EPIC", 
    "CREW_RARE", 
    "NO_NATION_TYPES", 
    "ORDER", 
    "PERSONAL", 
    "UNIVERSAL", 
    "UNIVERSAL_BROCHURE", 
    "UNIVERSAL_GUIDE"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CrewBooksTabView__lobbyContext", 
    "_getClientSectionKey", 
    "_getFilteredCriteria", 
    "_getItemTypeID", 
    "_getRequestCriteria", 
    "filterItems"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView._getClientSectionKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView._getFilteredCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView._getRequestCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invVehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getFilteredCriteria", 
    "_initFilter", 
    "_parseLoadedFilters", 
    "_prepareDataForFilterSaving", 
    "_shouldShowCounter", 
    "resetFilter", 
    "selectNation"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ItemsWithTypeAndNationFilterTabViewMeta.ItemsWithTypeAndNationFilterTabViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView._getFilteredCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView._initFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView._parseLoadedFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView._prepareDataForFilterSaving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView._shouldShowCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView.resetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView.selectNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab._CrewBooksFilterBit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "PERSONAL", 
    "RARE_1", 
    "RARE_2", 
    "RARE_3", 
    "UNIVERSAL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView._getFilteredCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView._getRequestCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.CrewBooksTabView._getClientSectionKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView - **INHERITS** -> gui.Scaleform.daapi.view.meta.ItemsWithTypeAndNationFilterTabViewMeta.ItemsWithTypeAndNationFilterTabViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView._shouldShowCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView._parseLoadedFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView._getFilteredCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView._initFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView._prepareDataForFilterSaving (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView.selectNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab.FiltrableInventoryCategoryByNationTabView.resetFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.crew_books_tab._CrewBooksFilterBit - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)