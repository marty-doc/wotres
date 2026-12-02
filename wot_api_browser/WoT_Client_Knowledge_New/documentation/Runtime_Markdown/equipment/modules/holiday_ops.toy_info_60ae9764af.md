# holiday_ops.toy_info

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.toy_info
- **Objects:** 82
- **Updated:** 2026-12-02 11:19:52

## Objects

### holiday_ops.toy_info

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/toy_info.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "CurrentToyInfo", 
    "IItemsCache", 
    "ILobbyContext", 
    "R", 
    "TOY_PREFIX", 
    "ToyTypes", 
    "YEARS_INFO", 
    "_BackportToyInfo", 
    "_CommonToyInfo", 
    "_SLOT_TYPE_ORDER", 
    "_SortPriorityPart", 
    "_logger", 
    "_packSortPriority", 
    "absolute_import", 
    "collectibles", 
    "dependency", 
    "division", 
    "holiday_ops", 
    "logging", 
    "namedtuple", 
    "registerInDict", 
    "viewvalues"
  ]
}

### holiday_ops.toy_info.CurrentToyInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "COLLECTION_NAME", 
    "_CurrentToyInfo__sortPriority", 
    "getSortPriority", 
    "getToyObject"
  ], 
  "bases": [
    "holiday_ops.toy_info._BackportToyInfo"
  ]
}

### holiday_ops.toy_info.CurrentToyInfo.getSortPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.CurrentToyInfo"
}

### holiday_ops.toy_info.CurrentToyInfo.getToyObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.CurrentToyInfo"
}

### holiday_ops.toy_info.IItemsCache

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

### holiday_ops.toy_info.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.toy_info.IItemsCache"
}

**Additional Topics:** Vehicles

### holiday_ops.toy_info.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.IItemsCache"
}

### holiday_ops.toy_info.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.IItemsCache"
}

### holiday_ops.toy_info.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.toy_info.IItemsCache"
}

### holiday_ops.toy_info.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.IItemsCache"
}

### holiday_ops.toy_info.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.IItemsCache"
}

### holiday_ops.toy_info.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.toy_info.IItemsCache"
}

**Additional Topics:** Client-Server Communication

### holiday_ops.toy_info.ILobbyContext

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

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Localization and Text

### holiday_ops.toy_info.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Battle Logic, Localization and Text

### holiday_ops.toy_info.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Localization and Text

### holiday_ops.toy_info.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Localization and Text

### holiday_ops.toy_info.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### holiday_ops.toy_info.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text

### holiday_ops.toy_info.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### holiday_ops.toy_info.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Battle Logic, Localization and Text

### holiday_ops.toy_info.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.toy_info.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration

### holiday_ops.toy_info.TOY_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

toy_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### holiday_ops.toy_info.ToyTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AIR_BALLOON", 
    "ALL", 
    "ATTRACTION", 
    "BALL", 
    "BRIDGE", 
    "CASTLE", 
    "COLOR_FIR", 
    "DECORATION", 
    "EXPOSITION", 
    "FERRIS_WHEEL", 
    "FLOOR", 
    "GARLAND", 
    "GARLAND_FAIR", 
    "GARLAND_FIR", 
    "GARLAND_INSTALLATION", 
    "GROUND_LIGHT", 
    "KIOSK", 
    "KITCHEN", 
    "MEGA", 
    "MEGA_FIR", 
    "MEGA_ILLUMINATION", 
    "MEGA_INSTALLATION", 
    "MEGA_TABLEFUL", 
    "PAVILION", 
    "PYRO", 
    "SACK_OWNER", 
    "SACK_OWNER_BOWL", 
    "SACK_OWNER_HAT", 
    "SACK_OWNER_HOUSE", 
    "SACK_OWNER_TOY", 
    "SCULPTURE", 
    "SCULPTURE_LIGHT", 
    "SNOW_ITEM", 
    "TABLE", 
    "TENT", 
    "TOP", 
    "TREES", 
    "USUAL_TYPES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.toy_info.YEARS_INFO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CURRENT_YEAR", 
    "CURRENT_YEAR_STR", 
    "FIRST_YEAR", 
    "YearType", 
    "_COLLECTION_KEY_BY_YEAR", 
    "_TOY_COLLECTION_BYTES_BY_YEAR", 
    "_TOY_COLLECTION_OFFSETS", 
    "_checkCorrectYearNum", 
    "_initToyCollectionOffsets", 
    "allYearsDecreasingIter", 
    "archiveYearsDecreasingIter", 
    "convertYearToNum", 
    "getCollectionKeyForYear", 
    "getToyCollectionBytesForYear", 
    "getToyCollectionMaxToyID", 
    "getToyCollectionOffsetForYear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.toy_info.YEARS_INFO.YearType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO"
}

### holiday_ops.toy_info.YEARS_INFO._checkCorrectYearNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO"
}

### holiday_ops.toy_info.YEARS_INFO._initToyCollectionOffsets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO"
}

### holiday_ops.toy_info.YEARS_INFO.allYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO"
}

### holiday_ops.toy_info.YEARS_INFO.archiveYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO"
}

**Additional Topics:** File System and Packages

### holiday_ops.toy_info.YEARS_INFO.convertYearToNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO"
}

### holiday_ops.toy_info.YEARS_INFO.getCollectionKeyForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO"
}

### holiday_ops.toy_info.YEARS_INFO.getToyCollectionBytesForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO"
}

### holiday_ops.toy_info.YEARS_INFO.getToyCollectionMaxToyID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO"
}

### holiday_ops.toy_info.YEARS_INFO.getToyCollectionOffsetForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO"
}

### holiday_ops.toy_info._BackportToyInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getDesc", 
    "getLocalKey", 
    "getName"
  ], 
  "bases": [
    "holiday_ops.toy_info._CommonToyInfo"
  ]
}

### holiday_ops.toy_info._BackportToyInfo.getDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info._BackportToyInfo"
}

### holiday_ops.toy_info._BackportToyInfo.getLocalKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info._BackportToyInfo"
}

### holiday_ops.toy_info._BackportToyInfo.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info._BackportToyInfo"
}

### holiday_ops.toy_info._CommonToyInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COLLECTION_NAME", 
    "_descriptor", 
    "_itemsCache", 
    "_lobbyCtx", 
    "getDropSource", 
    "getID", 
    "getIcon", 
    "getIconName", 
    "getToyType", 
    "isInCollection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.toy_info._CommonToyInfo.getDropSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info._CommonToyInfo"
}

### holiday_ops.toy_info._CommonToyInfo.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info._CommonToyInfo"
}

### holiday_ops.toy_info._CommonToyInfo.getIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info._CommonToyInfo"
}

### holiday_ops.toy_info._CommonToyInfo.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info._CommonToyInfo"
}

### holiday_ops.toy_info._CommonToyInfo.getToyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info._CommonToyInfo"
}

### holiday_ops.toy_info._CommonToyInfo.isInCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info._CommonToyInfo"
}

### holiday_ops.toy_info._SortPriorityPart

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SortPriorityPart(value, max)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "max", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### holiday_ops.toy_info._SortPriorityPart._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info._SortPriorityPart"
}

### holiday_ops.toy_info._SortPriorityPart._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SortPriorityPart object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info._SortPriorityPart"
}

### holiday_ops.toy_info._SortPriorityPart._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SortPriorityPart object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.toy_info._SortPriorityPart"
}

### holiday_ops.toy_info._SortPriorityPart.max

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.toy_info._SortPriorityPart"
}

### holiday_ops.toy_info._SortPriorityPart.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.toy_info._SortPriorityPart"
}

### holiday_ops.toy_info._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### holiday_ops.toy_info._packSortPriority

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.toy_info.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.toy_info.registerInDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (registryDict, keyName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.toy_info.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops.toy_info._SortPriorityPart - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- holiday_ops.toy_info._SortPriorityPart - **DECLARES_METHOD** -> holiday_ops.toy_info._SortPriorityPart._make (Runtime class dictionary)
- holiday_ops.toy_info._SortPriorityPart - **DECLARES_PROPERTY** -> holiday_ops.toy_info._SortPriorityPart.max (Runtime property descriptor)
- holiday_ops.toy_info._SortPriorityPart - **DECLARES_PROPERTY** -> holiday_ops.toy_info._SortPriorityPart.value (Runtime property descriptor)
- holiday_ops.toy_info._SortPriorityPart - **DECLARES_METHOD** -> holiday_ops.toy_info._SortPriorityPart._replace (Runtime class dictionary)
- holiday_ops.toy_info._SortPriorityPart - **DECLARES_METHOD** -> holiday_ops.toy_info._SortPriorityPart._asdict (Runtime class dictionary)
- holiday_ops.toy_info._CommonToyInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.toy_info._CommonToyInfo - **DECLARES_METHOD** -> holiday_ops.toy_info._CommonToyInfo.isInCollection (Runtime class dictionary)
- holiday_ops.toy_info._CommonToyInfo - **DECLARES_METHOD** -> holiday_ops.toy_info._CommonToyInfo.getDropSource (Runtime class dictionary)
- holiday_ops.toy_info._CommonToyInfo - **DECLARES_METHOD** -> holiday_ops.toy_info._CommonToyInfo.getIcon (Runtime class dictionary)
- holiday_ops.toy_info._CommonToyInfo - **DECLARES_METHOD** -> holiday_ops.toy_info._CommonToyInfo.getID (Runtime class dictionary)
- holiday_ops.toy_info._CommonToyInfo - **DECLARES_METHOD** -> holiday_ops.toy_info._CommonToyInfo.getIconName (Runtime class dictionary)
- holiday_ops.toy_info._CommonToyInfo - **DECLARES_METHOD** -> holiday_ops.toy_info._CommonToyInfo.getToyType (Runtime class dictionary)
- holiday_ops.toy_info - **IMPORTS** -> holiday_ops_common.items.collectibles (Runtime module namespace reference)
- holiday_ops.toy_info._BackportToyInfo - **INHERITS** -> holiday_ops.toy_info._CommonToyInfo (Runtime class __bases__)
- holiday_ops.toy_info._BackportToyInfo - **DECLARES_METHOD** -> holiday_ops.toy_info._BackportToyInfo.getLocalKey (Runtime class dictionary)
- holiday_ops.toy_info._BackportToyInfo - **DECLARES_METHOD** -> holiday_ops.toy_info._BackportToyInfo.getDesc (Runtime class dictionary)
- holiday_ops.toy_info._BackportToyInfo - **DECLARES_METHOD** -> holiday_ops.toy_info._BackportToyInfo.getName (Runtime class dictionary)
- holiday_ops.toy_info.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.toy_info.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.toy_info.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.toy_info.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.toy_info.IItemsCache.items (Runtime property descriptor)
- holiday_ops.toy_info.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.toy_info.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.toy_info.IItemsCache - **DECLARES_METHOD** -> holiday_ops.toy_info.IItemsCache.update (Runtime class dictionary)
- holiday_ops.toy_info.IItemsCache - **DECLARES_METHOD** -> holiday_ops.toy_info.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.toy_info.IItemsCache - **DECLARES_METHOD** -> holiday_ops.toy_info.IItemsCache.init (Runtime class dictionary)
- holiday_ops.toy_info.IItemsCache - **DECLARES_METHOD** -> holiday_ops.toy_info.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_PROPERTY** -> holiday_ops.toy_info.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_PROPERTY** -> holiday_ops.toy_info.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.toy_info.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.toy_info.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.toy_info - **IMPORTS** -> holiday_ops_common.items.holiday_ops (Runtime module namespace reference)
- holiday_ops.toy_info - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.toy_info.YEARS_INFO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.toy_info.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.toy_info.YEARS_INFO.archiveYearsDecreasingIter (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.toy_info.YEARS_INFO._checkCorrectYearNum (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.toy_info.YEARS_INFO.getCollectionKeyForYear (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.toy_info.YEARS_INFO.allYearsDecreasingIter (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.toy_info.YEARS_INFO.YearType (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.toy_info.YEARS_INFO.getToyCollectionMaxToyID (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.toy_info.YEARS_INFO.getToyCollectionOffsetForYear (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.toy_info.YEARS_INFO.convertYearToNum (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.toy_info.YEARS_INFO.getToyCollectionBytesForYear (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.toy_info.YEARS_INFO._initToyCollectionOffsets (Runtime class dictionary)
- holiday_ops.toy_info - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.toy_info.ToyTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.toy_info.CurrentToyInfo - **INHERITS** -> holiday_ops.toy_info._BackportToyInfo (Runtime class __bases__)
- holiday_ops.toy_info.CurrentToyInfo - **DECLARES_METHOD** -> holiday_ops.toy_info.CurrentToyInfo.getToyObject (Runtime class dictionary)
- holiday_ops.toy_info.CurrentToyInfo - **DECLARES_METHOD** -> holiday_ops.toy_info.CurrentToyInfo.getSortPriority (Runtime class dictionary)
- holiday_ops.toy_info - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)