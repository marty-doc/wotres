# gui.impl.lobby.crew.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.utils
- **Objects:** 113
- **Updated:** 2026-12-02 11:11:37

## Objects

### gui.impl.lobby.crew.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "ALT_VOICES_PREVIEW", 
    "BOOSTER_ICON_MAPPING", 
    "CONST_CONTAINER", 
    "CREW_BOOK_RARITY", 
    "CREW_GENDER_SWITCHES", 
    "DocumentRecord", 
    "GUI_NATIONS_ORDER_INDEX", 
    "IGoodiesCache", 
    "IItemsCache", 
    "InfoTipModel", 
    "R", 
    "REQ_CRITERIA", 
    "RewardItemModel", 
    "STORE_CONSTANTS", 
    "Settings", 
    "SoundGroups", 
    "TRAINING_TIPS", 
    "VEHICLE_TAGS", 
    "VEHICLE_TAGS_FILTER", 
    "backport", 
    "convertMoneyToTuple", 
    "defaultdict", 
    "dependency", 
    "discountPercent", 
    "getDocGroupValues", 
    "getMetoringLicensesAmount", 
    "getRentCriteria", 
    "getTip", 
    "i18n", 
    "itertools", 
    "jsonArgsConverter", 
    "loadDoNotOpenTips", 
    "namedtuple", 
    "packBoostersCompensationData", 
    "packCompensationData", 
    "playRecruitVoiceover", 
    "saveDoNotOpenTip", 
    "setTextFormatter", 
    "strcmp", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.CONST_CONTAINER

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.CREW_BOOK_RARITY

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.CREW_GENDER_SWITCHES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT", 
    "FEMALE", 
    "GENDER_ALL", 
    "GROUP", 
    "MALE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.DocumentRecord

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DocumentRecord(id, group, value)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "group", 
    "id", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.DocumentRecord._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.DocumentRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.DocumentRecord._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DocumentRecord object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.DocumentRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.DocumentRecord._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DocumentRecord object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.DocumentRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.DocumentRecord.group

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.utils.DocumentRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.DocumentRecord.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.utils.DocumentRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.DocumentRecord.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.utils.DocumentRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.utils.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.utils.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.utils.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.utils.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.utils.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.utils.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.utils.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.utils.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.utils.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.utils.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.utils.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.utils.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.utils.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.utils.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.utils.IItemsCache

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

### gui.impl.lobby.crew.utils.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.utils.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.utils.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.InfoTipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getText", 
    "getType", 
    "setId", 
    "setText", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.InfoTipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.InfoTipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.InfoTipModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.InfoTipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.InfoTipModel.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.InfoTipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.utils.InfoTipModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.InfoTipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.InfoTipModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.InfoTipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.InfoTipModel.setText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.InfoTipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.utils.InfoTipModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.InfoTipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.utils.REQ_CRITERIA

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

### gui.impl.lobby.crew.utils.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.crew.utils.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.utils.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.utils.RewardItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getType", 
    "setIcon", 
    "setType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.utils.RewardItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.utils.RewardItemModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.utils.RewardItemModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.utils.RewardItemModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.utils.RewardItemModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.utils.STORE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "ACTION_CARD_NORMAL_SELECT_FRAME_LABEL", 
    "ACTION_CARD_SMALL_SELECT_FRAME_LABEL", 
    "ACTION_EMPTY_LINKAGE", 
    "ALL_FILTER_NAME", 
    "ALL_KIND_FIT", 
    "ARMOR_PIERCING_CR_SHELL", 
    "ARMOR_PIERCING_SHELL", 
    "AT_SPG_FILTER_NAME", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_FILTER_VO_CLASS", 
    "BROCKEN_EXTRA_NAME", 
    "CHASSIS_MODULE_NAME", 
    "CREW_BOOKS", 
    "CREW_BOOK_FILTER_VO_CLASS", 
    "CURRENT_VEHICLE_ARTEFACT_FIT", 
    "CURRENT_VEHICLE_SHELL_FIT", 
    "ENGINE_MODULE_NAME", 
    "EQUIPMENT", 
    "EXT_FIT_ITEMS_FILTERS_VO_CLASS", 
    "FIT_ITEMS_FILTERS_VO_CLASS", 
    "FOR_BROCHURE_FIT", 
    "FOR_CREW_BOOK_FIT", 
    "FOR_CREW_FIT", 
    "FOR_EQUIPMENT_FIT", 
    "FOR_GUIDE_FIT", 
    "FOR_PERSONAL_BOOK_FIT", 
    "GUN_MODULE_NAME", 
    "HEAVY_TANK_FILTER_NAME", 
    "HIGH_EXPLOSIVE_SHELL", 
    "HOLLOW_CHARGE_SHELL", 
    "ICON_SIZE_LARGE", 
    "ICON_SIZE_MEDIUM", 
    "ICON_SIZE_SMALL", 
    "INVENTORY", 
    "INVENTORY_VEHICLE_SHELL_FIT", 
    "IN_HANGAR_EXTRA_NAME", 
    "LIGHT_TANK_FILTER_NAME", 
    "LOCKED_EXTRA_NAME", 
    "MEDIUM_TANK_FILTER_NAME", 
    "MODULE", 
    "MY_VEHICLES_ARTEFACT_FIT", 
    "MY_VEHICLES_SHELL_FIT", 
    "ON_VEHICLE_EXTRA_NAME", 
    "OPTIONAL_DEVICE", 
    "OTHER_VEHICLES_ARTEFACT_FIT", 
    "OTHER_VEHICLES_SHELL_FIT", 
    "PREMIUM_IGR_EXTRA_NAME", 
    "RADIO_MODULE_NAME", 
    "RENTALS_EXTRA_NAME", 
    "RESTORE_VEHICLE", 
    "SHELL", 
    "SHOP", 
    "SHOP_VEHICLES_FILTERS_VO_CLASS", 
    "SPG_FILTER_NAME", 
    "STORE", 
    "STORE_ACTIONS", 
    "TRADE_IN_VEHICLE", 
    "TURRET_MODULE_NAME", 
    "VEHICLE", 
    "VEHICLES_FILTERS_VO_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.utils.TRAINING_TIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL_FULL_TRAINED", 
    "FULL_TRAINED_FEW_MEMBERS", 
    "FULL_TRAINED_PERSONAL", 
    "LOW_PE_CREW", 
    "LOW_PE_NOT_FULL_CREW", 
    "LOW_PE_NOT_TRAINED_CREW", 
    "LOW_PE_NOT_TRAINED_NOT_FULL_CREW", 
    "LOW_PE_TIPS_PERSONAL", 
    "NOT_FULL_AND_NOT_TRAINED_CREW", 
    "NOT_FULL_CREW", 
    "NOT_TRAINED_THIS_VEHICLE", 
    "WILL_FULL_TRAINED_CREW", 
    "WILL_FULL_TRAINED_FEW_MEMBERS", 
    "WILL_FULL_TRAINED_PERSONAL", 
    "tips"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.VEHICLE_TAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.utils.convertMoneyToTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (money)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.defaultdict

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.utils.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.discountPercent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, defaultValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.getDocGroupValues

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.getMetoringLicensesAmount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.getRentCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.getTip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tipID, tipType, **forPlaceHolders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.jsonArgsConverter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fields=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.loadDoNotOpenTips

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.packBoostersCompensationData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.packCompensationData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.playRecruitVoiceover

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (voiceoverParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.saveDoNotOpenTip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (doNotOpenTip)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.utils.setTextFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tipID, forPlaceHolders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.utils.strcmp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (word1, word2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.crew.utils.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.crew.utils.defaultdict - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.defaultdict.copy (Runtime class dictionary)
- gui.impl.lobby.crew.utils.DocumentRecord - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.crew.utils.DocumentRecord - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.utils.DocumentRecord.group (Runtime property descriptor)
- gui.impl.lobby.crew.utils.DocumentRecord - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.DocumentRecord._make (Runtime class dictionary)
- gui.impl.lobby.crew.utils.DocumentRecord - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.utils.DocumentRecord.value (Runtime property descriptor)
- gui.impl.lobby.crew.utils.DocumentRecord - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.utils.DocumentRecord.id (Runtime property descriptor)
- gui.impl.lobby.crew.utils.DocumentRecord - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.DocumentRecord._replace (Runtime class dictionary)
- gui.impl.lobby.crew.utils.DocumentRecord - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.DocumentRecord._asdict (Runtime class dictionary)
- gui.impl.lobby.crew.utils - **IMPORTS** -> Settings (Runtime module namespace reference)
- gui.impl.lobby.crew.utils - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.utils.InfoTipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.utils.InfoTipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.InfoTipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.utils.InfoTipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.InfoTipModel.getType (Runtime class dictionary)
- gui.impl.lobby.crew.utils.InfoTipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.InfoTipModel.getId (Runtime class dictionary)
- gui.impl.lobby.crew.utils.InfoTipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.InfoTipModel.getText (Runtime class dictionary)
- gui.impl.lobby.crew.utils.InfoTipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.InfoTipModel.setId (Runtime class dictionary)
- gui.impl.lobby.crew.utils.InfoTipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.InfoTipModel.setText (Runtime class dictionary)
- gui.impl.lobby.crew.utils.InfoTipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.InfoTipModel.setType (Runtime class dictionary)
- gui.impl.lobby.crew.utils - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.impl.lobby.crew.utils.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.utils.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.utils.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.utils.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.utils.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.utils.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.utils.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.utils.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.utils.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.utils.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.utils.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.utils - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.crew.utils.TRAINING_TIPS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.utils.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.utils.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.lobby.crew.utils.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.lobby.crew.utils.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.lobby.crew.utils.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.lobby.crew.utils.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.lobby.crew.utils.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.lobby.crew.utils.CREW_GENDER_SWITCHES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.utils.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.crew.utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.crew.utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.crew.utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.crew.utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.crew.utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.crew.utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.crew.utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.crew.utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.crew.utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.crew.utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.crew.utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.crew.utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.crew.utils.RewardItemModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel (Runtime class __bases__)
- gui.impl.lobby.crew.utils.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.RewardItemModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.crew.utils.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.RewardItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.utils.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.RewardItemModel.getType (Runtime class dictionary)
- gui.impl.lobby.crew.utils.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.RewardItemModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.crew.utils.RewardItemModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.RewardItemModel.setType (Runtime class dictionary)
- gui.impl.lobby.crew.utils - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.utils - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.impl.lobby.crew.utils.STORE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.utils - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.crew.utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.utils.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.crew.utils.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)