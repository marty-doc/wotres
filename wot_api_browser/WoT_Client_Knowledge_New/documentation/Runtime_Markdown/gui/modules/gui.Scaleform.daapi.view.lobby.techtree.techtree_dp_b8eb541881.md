# gui.Scaleform.daapi.view.lobby.techtree.techtree_dp

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.techtree.techtree_dp
- **Objects:** 149
- **Updated:** 2026-12-02 11:02:15

## Objects

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "BaseNode", 
    "DEFAULT_UNLOCK_PROPS", 
    "DISPLAY_SETTINGS", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "GUI_NATIONS_ORDER_INDEX", 
    "IItemsCache", 
    "IS_DEVELOPMENT", 
    "ITechTreeEventsListener", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "NATION_TREE_REL_FILE_PATH", 
    "NATION_TREE_REL_PREMIUM_FILE_PATH", 
    "NODE_ORDER_PREFIX_COMMON", 
    "NODE_ORDER_PREFIX_PREMIUM", 
    "REQ_CRITERIA", 
    "ResMgr", 
    "SoftException", 
    "TOOLTIPS_CONSTANTS", 
    "TREE_SHARED_REL_FILE_PATH", 
    "UNKNOWN_VEHICLE_LEVEL", 
    "UnlockProps", 
    "UnlockStats", 
    "_AnnouncementInfo", 
    "_ConfigError", 
    "_TechTreeDataProvider", 
    "_VEHICLE", 
    "_VEHICLE_TYPE_NAME", 
    "_makeLines", 
    "_xml", 
    "absolute_import", 
    "calculateMaxPossibleFreeXp", 
    "defaultdict", 
    "dependency", 
    "g_techTreeDP", 
    "getTypeOfCompactDescr", 
    "listvalues", 
    "namedtuple", 
    "nations", 
    "operator", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "xrange"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.BaseNode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "isAnnouncement", 
    "isFound", 
    "itemTypeID", 
    "nationID", 
    "nodeCD", 
    "nodeName", 
    "order"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.DEFAULT_UNLOCK_PROPS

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "actions", 
    "fini", 
    "getActiveAction", 
    "getFinishTime", 
    "getNations", 
    "getTimeTillEnd", 
    "getUserName", 
    "getVehicles", 
    "hasActiveAction", 
    "init", 
    "onEventsUpdated", 
    "onSettingsChanged", 
    "setNationViewed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.actions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getActiveAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getNations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getTimeTillEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.hasActiveAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.setNationViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.NATION_TREE_REL_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/flash/techtree/{}-tree.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.NATION_TREE_REL_PREMIUM_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/flash/techtree/{}-premium.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.NODE_ORDER_PREFIX_COMMON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.NODE_ORDER_PREFIX_PREMIUM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.SoftException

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.TREE_SHARED_REL_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/flash/techtree/tree-shared.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UNKNOWN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockProps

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockProps.makeTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockProps"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats.getVehTotalXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats.getVehXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats.isSeqUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seq)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_AnnouncementInfo(userString, tooltip, tags, level, icon, isElite)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "icon", 
    "isElite", 
    "level", 
    "tags", 
    "tooltip", 
    "userString"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _AnnouncementInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _AnnouncementInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.icon

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.tags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.userString

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._ConfigError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "_TechTreeDataProvider__announcementCDToName", 
    "_TechTreeDataProvider__announcements", 
    "_TechTreeDataProvider__availableNations", 
    "_TechTreeDataProvider__displayInfo", 
    "_TechTreeDataProvider__displaySettings", 
    "_TechTreeDataProvider__getLineInfo", 
    "_TechTreeDataProvider__getNextTypeID", 
    "_TechTreeDataProvider__getNodeByName", 
    "_TechTreeDataProvider__gridSettings", 
    "_TechTreeDataProvider__isBoundActionNode", 
    "_TechTreeDataProvider__loaded", 
    "_TechTreeDataProvider__makeAbsoluteCoordinates", 
    "_TechTreeDataProvider__makeGridCoordsWithRoot", 
    "_TechTreeDataProvider__makeGridCoordsWoRoot", 
    "_TechTreeDataProvider__makeGridSettings", 
    "_TechTreeDataProvider__nextAnnouncements", 
    "_TechTreeDataProvider__nextLevels", 
    "_TechTreeDataProvider__nextTypeIDs", 
    "_TechTreeDataProvider__nodes", 
    "_TechTreeDataProvider__override", 
    "_TechTreeDataProvider__premiumGridSettings", 
    "_TechTreeDataProvider__readAnnouncements", 
    "_TechTreeDataProvider__readAvailableNations", 
    "_TechTreeDataProvider__readDefaultLine", 
    "_TechTreeDataProvider__readNation", 
    "_TechTreeDataProvider__readNodeLines", 
    "_TechTreeDataProvider__readNodeList", 
    "_TechTreeDataProvider__readShared", 
    "_TechTreeDataProvider__readSharedMetrics", 
    "_TechTreeDataProvider__topItems", 
    "_TechTreeDataProvider__topLevels", 
    "_TechTreeDataProvider__unlockPrices", 
    "_clear", 
    "_findNext2Unlock", 
    "_getNationsMenuItem", 
    "getAllPossibleItems2Unlock", 
    "getAllVehiclePossibleXP", 
    "getAnnouncementByCD", 
    "getAnnouncementByName", 
    "getAvailableNations", 
    "getAvailableNationsIndices", 
    "getBlueprintDiscountData", 
    "getDisplaySettings", 
    "getGridSettings", 
    "getNationTreeIterator", 
    "getNationsMenuDataProvider", 
    "getNext2UnlockByItems", 
    "getNextAnnouncements", 
    "getNextLevel", 
    "getOldAndNewCost", 
    "getPremiumGridSettings", 
    "getTopLevel", 
    "getUnlockPrices", 
    "getUnlockProps", 
    "getUnlockedVehicleItems", 
    "isActionEndNode", 
    "isActionStartNode", 
    "isNext2Unlock", 
    "isVehicleAvailableToUnlock", 
    "itemsCache", 
    "load", 
    "setOverride", 
    "techTreeEventsListener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__getLineInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, lineName, nodeCD, outPin, inPin, lineShared)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__getNextTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__getNodeByName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__isBoundActionNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node, boundNodes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__makeAbsoluteCoordinates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__makeGridCoordsWithRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, grid, rows, columns)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__makeGridCoordsWoRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, grid, rows, columns)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__makeGridSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, grid, rows, columns)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readAnnouncements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, root)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readAvailableNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, root)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readDefaultLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shared, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readNation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readNodeLines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentCD, nation, xmlCtx, section, shared)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readNodeList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readShared

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readSharedMetrics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shared, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._findNext2Unlock

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._getNationsMenuItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAllPossibleItems2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, unlocked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAllVehiclePossibleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD, unlockStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAnnouncementByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAnnouncementByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAvailableNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAvailableNationsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getBlueprintDiscountData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getDisplaySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getGridSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNationTreeIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNationsMenuDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNext2UnlockByItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNextAnnouncements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNextLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getOldAndNewCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getPremiumGridSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getTopLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getUnlockPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getUnlockProps

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getUnlockedVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, unlocked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.isActionEndNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.isActionStartNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.isNext2Unlock

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.isVehicleAvailableToUnlock

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.setOverride

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._VEHICLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._VEHICLE_TYPE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehicle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._makeLines

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.calculateMaxPossibleFreeXp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.defaultdict"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.getTypeOfCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.defaultdict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.defaultdict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getPremiumGridSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.isVehicleAvailableToUnlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.isNext2Unlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__makeAbsoluteCoordinates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAnnouncementByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNationsMenuDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.setOverride (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.isActionStartNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readAnnouncements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readShared (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getUnlockPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readDefaultLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__getNodeByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getUnlockedVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getOldAndNewCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNationTreeIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAvailableNations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readNodeList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.isActionEndNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readSharedMetrics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__getNextTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__makeGridCoordsWithRoot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._getNationsMenuItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__isBoundActionNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNext2UnlockByItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getDisplaySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNextLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._findNext2Unlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getGridSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNextAnnouncements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAvailableNationsIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getUnlockProps (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readNodeLines (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readAvailableNations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAllPossibleItems2Unlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__getLineInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getBlueprintDiscountData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__makeGridCoordsWoRoot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__makeGridSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAllVehiclePossibleXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAnnouncementByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getTopLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp - **IMPORTS** -> items._xml (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._ConfigError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockProps - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockProps - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockProps.makeTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.userString (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.tooltip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats.getVehXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats.getVehTotalXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats.isSeqUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats.isUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.BaseNode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getActiveAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.setNationViewed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getFinishTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getNations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.hasActiveAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.actions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getTimeTillEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp - **IMPORTS** -> typing (Runtime module namespace reference)