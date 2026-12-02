# gui.Scaleform.daapi.view.lobby.techtree.settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.techtree.settings
- **Objects:** 77
- **Updated:** 2026-12-02 11:02:15

## Objects

### gui.Scaleform.daapi.view.lobby.techtree.settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BpfProps", 
    "DEFAULT_UNLOCK_PROPS", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "LOG_DEBUG", 
    "MAX_PATH_LIMIT", 
    "NATION_TREE_REL_FILE_PATH", 
    "NATION_TREE_REL_PREMIUM_FILE_PATH", 
    "NODE_ORDER_PREFIX_COMMON", 
    "NODE_ORDER_PREFIX_PREMIUM", 
    "NODE_STATE", 
    "NODE_STATE_FLAGS", 
    "RESEARCH_ITEMS", 
    "RequestState", 
    "SelectedNation", 
    "TREE_SHARED_REL_FILE_PATH", 
    "UNKNOWN_VEHICLE_LEVEL", 
    "UnlockProps", 
    "UnlockStats", 
    "VEHICLE_CLASS_TAGS", 
    "VehicleClassInfo", 
    "_DEFAULT_BPF_PROPS", 
    "_VEHICLE_TYPE_NAME", 
    "absolute_import", 
    "defaultdict", 
    "getTypeInfoByName", 
    "namedtuple", 
    "nations", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BpfProps(filledCount, totalCount, canConvert)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "canConvert", 
    "filledCount", 
    "totalCount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BpfProps object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BpfProps object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps.canConvert

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps.filledCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps.totalCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.DEFAULT_UNLOCK_PROPS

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

### gui.Scaleform.daapi.view.lobby.techtree.settings.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.techtree.settings.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.MAX_PATH_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.NATION_TREE_REL_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/flash/techtree/{}-tree.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.NATION_TREE_REL_PREMIUM_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/flash/techtree/{}-premium.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_ORDER_PREFIX_COMMON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_ORDER_PREFIX_PREMIUM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.addIfNot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.canTradeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.canTradeOff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.change2Unlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.changeLast2Buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, isLast2Buy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.hasBlueprints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.inInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isActionVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isAnnouncement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isAvailable2Buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isAvailable2Sell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isAvailable2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isBuyForCredits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isBuyForGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isCollectible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isCollectibleActionVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isNext2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isRentAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isRentalOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isVehicleCanBeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isWasInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.printStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.removeIfHas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.setNext2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE_FLAGS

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.settings.RequestState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_RequestState__states", 
    "inProcess", 
    "received", 
    "sent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.RequestState.inProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.RequestState"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.RequestState.received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.RequestState"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.RequestState.sent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.RequestState"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation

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

### gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation.byDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation.select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.TREE_SHARED_REL_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/flash/techtree/tree-shared.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.UNKNOWN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps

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

### gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps.makeTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats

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

### gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats.getVehTotalXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats.getVehXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats.isSeqUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seq)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.VehicleClassInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleClassInfo__info", 
    "clear", 
    "getInfoByTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.VehicleClassInfo.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.VehicleClassInfo"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.VehicleClassInfo.getInfoByTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.VehicleClassInfo"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings._DEFAULT_BPF_PROPS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "filledCount", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "totalCount", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "canConvert", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings._VEHICLE_TYPE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehicle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.defaultdict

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

### gui.Scaleform.daapi.view.lobby.techtree.settings.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.settings.defaultdict"
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.getTypeInfoByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.settings.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.techtree.settings.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.settings.defaultdict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.defaultdict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE_FLAGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.settings.VehicleClassInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.settings.VehicleClassInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.VehicleClassInfo.getInfoByTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.VehicleClassInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.VehicleClassInfo.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps.filledCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps.canConvert (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps.totalCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps.makeTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.techtree.settings.BpfProps (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.techtree.settings.RequestState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.settings.RequestState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.RequestState.received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.RequestState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.RequestState.sent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.RequestState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.RequestState.inProcess (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation.getIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation.byDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.SelectedNation.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats.getVehXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats.getVehTotalXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats.isSeqUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats.isUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.settings - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.techtree.settings - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.inInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isActionVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isNext2Unlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isRentAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isBuyForGold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isPremium (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.canTradeIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.removeIfHas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.addIfNot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.setNext2Unlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isCollectible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.printStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isAvailable2Sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.change2Unlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isWasInBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isBuyForCredits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isAvailable2Unlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.canTradeOff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.hasBlueprints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isVehicleCanBeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isAvailable2Buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isCollectibleActionVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isRentalOver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.changeLast2Buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isAnnouncement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.settings.NODE_STATE.isUnlocked (Runtime class dictionary)