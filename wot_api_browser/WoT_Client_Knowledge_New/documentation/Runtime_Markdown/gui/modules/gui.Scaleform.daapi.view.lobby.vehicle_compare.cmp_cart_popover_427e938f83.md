# gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover
- **Objects:** 213
- **Updated:** 2026-12-02 11:02:24

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_cart_popover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AVAILABLE_NAMES", 
    "IItemsCache", 
    "ILobbyContext", 
    "IVehicleComparisonBasket", 
    "LOG_ERROR", 
    "RES_ICONS", 
    "SortableDAAPIDataProvider", 
    "VEH_COMPARE", 
    "VehicleCompareCartPopover", 
    "VehicleCompareCartPopoverMeta", 
    "_VehicleCompareCartDataProvider", 
    "_ms", 
    "absolute_import", 
    "dependency", 
    "g_prbLoader", 
    "getNationsFilterAssetPath", 
    "getTypeSmallIconPath", 
    "packHeaderColumnData", 
    "showVehicleCompare", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getSelectedIdxHandler", 
    "pyGetSelectedIdx", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "pySortOn", 
    "sortOnHandler", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.getSelectedIdxHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.pyRequestItemAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.pyRequestItemRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startIndex, endIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.pySortOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields, order)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.sortOnHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.sortedCollection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VEH_COMPARE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 192, 
  "attribute_names": [
    "ADDVEHPOPOVER_BTNADD", 
    "ADDVEHPOPOVER_BTNCANCEL", 
    "ADDVEHPOPOVER_HEADER", 
    "ADDVEHPOPOVER_SHOWONLYMYVAHICLES", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE_HEADER", 
    "ADDVEHPOPOVER_VEHICLENAME", 
    "CARTPOPOVER_CONFIGURATIONTYPE_BASIC", 
    "CARTPOPOVER_CONFIGURATIONTYPE_CURRENT", 
    "CARTPOPOVER_CONFIGURATIONTYPE_CUSTOM", 
    "CARTPOPOVER_CONFIGURATIONTYPE_ENUM", 
    "CARTPOPOVER_CONFIGURATIONTYPE_PREMIUM", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP_ATTENTION", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_GOTOCOMPAREBTN_LABEL", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEALLBTN_LABEL", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_SORTING_NATION", 
    "CARTPOPOVER_SORTING_NATION_BODY", 
    "CARTPOPOVER_SORTING_NATION_HEADER", 
    "CARTPOPOVER_SORTING_VEHLVL", 
    "CARTPOPOVER_SORTING_VEHLVL_BODY", 
    "CARTPOPOVER_SORTING_VEHLVL_HEADER", 
    "CARTPOPOVER_SORTING_VEHNAME", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP_BODY", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP_HEADER", 
    "CARTPOPOVER_SORTING_VEHTYPE", 
    "CARTPOPOVER_SORTING_VEHTYPE_BODY", 
    "CARTPOPOVER_SORTING_VEHTYPE_HEADER", 
    "CARTPOPOVER_TITLE", 
    "COMPAREVEHICLEBTN_TOOLTIPS_DISABLEDONSERVER_ATTENTION", 
    "HEADER_CLOSEBTN_LABEL", 
    "MENU_CLONEFORCOMPARE", 
    "MODULESVIEW_CLOSEBTNLABEL", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_COMPAREBTNLABEL", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_RESETBTNLABEL", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_TITLE", 
    "MODULESVIEW_VEHICLESTATUS_INHANGAR", 
    "MODULESVIEW_VEHICLESTATUS_READYTOBUY", 
    "MODULESVIEW_VEHICLESTATUS_READYTORESEARCH", 
    "SKILLSCONF_EMPTY", 
    "SKILLSCONF_EMPTYTOOLTIP_BODY", 
    "SKILLSCONF_EMPTYTOOLTIP_HEADER", 
    "SKILLSCONF_HEADER", 
    "SKILLSELECT_BONUSSKILLS", 
    "SKILLSELECT_BUTTON_ADDTOCOMPARE", 
    "SKILLSELECT_BUTTON_CANCEL", 
    "SKILLSELECT_BUTTON_RESTORE", 
    "SKILLSELECT_MAJORSKILLS", 
    "SKILLSELECT_TOOLTIPHINT", 
    "SKILLSELECT_TOOLTIP_ADDITIONALROLES", 
    "SKILLSELECT_TOOLTIP_GENERALPRINCIPLE", 
    "SKILLSELECT_TOOLTIP_GENERALPRINCIPLEDESCRIPTION", 
    "SKILLSELECT_TOOLTIP_HEADING", 
    "SKILLSELECT_TOOLTIP_ROLES", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_HEADER", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_HEADER", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "VEHCONF_APPLYBTNLABEL", 
    "VEHCONF_BTNCLEANUP", 
    "VEHCONF_CANCELBTNLABEL", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_CONFAVAILABLE", 
    "VEHCONF_DOESNTAFFECT", 
    "VEHCONF_EQUIPMENT", 
    "VEHCONF_HEADER", 
    "VEHCONF_MODIFICATIONS_CHOOSE", 
    "VEHCONF_MODIFICATIONS_TITLE", 
    "VEHCONF_MODULES", 
    "VEHCONF_RESETBTNLABEL", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP_BODY", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP_HEADER", 
    "VEHCONF_TOOLTIPS_CAMOINFO", 
    "VEHCONF_TOOLTIPS_CAMOINFODISABLED_BODY", 
    "VEHCONF_TOOLTIPS_CAMOINFODISABLED_HEADER", 
    "VEHCONF_TOOLTIPS_CAMOTITLE", 
    "VEHCONF_TOOLTIPS_DEFCAMOINFO", 
    "VEHCONF_TOOLTIPS_DEVICENOTAFFECTEDTTC", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_DESCRIPTION", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_REMOVE", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_TITLE", 
    "VEHCONF_TOOLTIPS_REVERTBTN_BODY", 
    "VEHCONF_TOOLTIPS_REVERTBTN_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESLABEL_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESLABEL_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESOFF_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESOFF_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESON_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESON_HEADER", 
    "VEHCONF_TOPMODULESBTNLABEL", 
    "VEHCONF_TOPMODULESLABEL", 
    "VEHICLECOMPAREVIEW_BTNADDVEHICLES", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_BASIC", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_CURRENT", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_CUSTOM", 
    "VEHICLECOMPAREVIEW_CONFIGURE", 
    "VEHICLECOMPAREVIEW_TOHANGAR", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_ADDVEHICLES_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_ADDVEHICLES_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_CONFIGURE_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_CONFIGURE_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEALLVEHICLES_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEALLVEHICLES_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEFROMCOMPARE_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEFROMCOMPARE_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOHANGAR_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOHANGAR_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOPREVIEW_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOPREVIEW_HEADER", 
    "VEHICLECOMPAREVIEW_TOPPANEL_NOVEHICLE", 
    "VEHICLECOMPAREVIEW_TOPPANEL_PREMIUM", 
    "VEHICLECOMPAREVIEW_TOPPANEL_VEHICLESCOUNT", 
    "VEHICLECOMPAREVIEW_TOPREVIEW", 
    "VEHPREVIEW_COMPAREINFO_ADDTOCOMPARE", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_BODY", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_HEADER", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_BODY", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_HEADER", 
    "cartpopover_configurationtype"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VEH_COMPARE.cartpopover_configurationtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VEH_COMPARE"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_VehicleCompareCartPopover__initControls", 
    "_VehicleCompareCartPopover__onBasketChange", 
    "_VehicleCompareCartPopover__onServerSettingChanged", 
    "_VehicleCompareCartPopover__onVehCmpBasketStateChanged", 
    "_VehicleCompareCartPopover__updateButtonsState", 
    "_dispose", 
    "_populate", 
    "comparisonBasket", 
    "gotoCompareView", 
    "lobbyContext", 
    "onWindowClose", 
    "remove", 
    "removeAll"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleCompareCartPopoverMeta.VehicleCompareCartPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__initControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__onBasketChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__onVehCmpBasketStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__updateButtonsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover.gotoCompareView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover.removeAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_getDPS", 
    "as_setInitDataS", 
    "as_updateClearBtnPropsS", 
    "as_updateToCmpBtnPropsS", 
    "gotoCompareView", 
    "remove", 
    "removeAll"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.as_getDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.as_updateClearBtnPropsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.as_updateToCmpBtnPropsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.gotoCompareView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.removeAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_VehicleCompareCartDataProvider__basketChanged", 
    "_makeVO", 
    "buildList", 
    "clear", 
    "collection", 
    "comparisonBasket", 
    "emptyItem", 
    "fini", 
    "getSelectedIdx", 
    "getVO", 
    "itemsCache", 
    "pyGetSelectedIdx", 
    "rebuildList", 
    "refreshRandomItems", 
    "refreshSingleItem", 
    "setFlashObject", 
    "setSelectedID"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider._VehicleCompareCartDataProvider__basketChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider._makeVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changedVehsCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.getSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.rebuildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.refreshRandomItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.refreshSingleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.setFlashObject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.getNationsFilterAssetPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.getTypeSmallIconPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.packHeaderColumnData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.showVehicleCompare

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleCompareCartPopoverMeta.VehicleCompareCartPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover.gotoCompareView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover.removeAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__updateButtonsState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__onVehCmpBasketStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__initControls (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__onBasketChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.gotoCompareView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.as_getDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.as_updateClearBtnPropsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.removeAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.as_updateToCmpBtnPropsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.refreshRandomItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider._VehicleCompareCartDataProvider__basketChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.refreshSingleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.setFlashObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VEH_COMPARE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VEH_COMPARE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VEH_COMPARE.cartpopover_configurationtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)