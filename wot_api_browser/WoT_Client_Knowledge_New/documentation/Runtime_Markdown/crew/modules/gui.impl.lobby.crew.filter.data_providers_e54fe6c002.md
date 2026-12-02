# gui.impl.lobby.crew.filter.data_providers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.filter.data_providers
- **Objects:** 335
- **Updated:** 2026-12-02 11:11:28

## Objects

### gui.impl.lobby.crew.filter.data_providers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/filter/data_providers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "CompoundDataProvider", 
    "CrewSkinsDataProvider", 
    "DocumentsDataProvider", 
    "Event", 
    "FilterableItemsDataProvider", 
    "GRADE_ELITE", 
    "GRADE_PREMIUM", 
    "GRADE_PRIMARY", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS_ORDER_INDEX", 
    "GUI_NATIONS_ORDER_INDICES", 
    "IItemsCache", 
    "JunkTankmenDataProvider", 
    "MAX_VEHICLE_LEVEL", 
    "MentorDataProvider", 
    "Optional", 
    "OrderedDict", 
    "REQ_CRITERIA", 
    "RecruitsChangeDataProvider", 
    "RecruitsDataProvider", 
    "RequestCriteria", 
    "SortHeap", 
    "Tankman", 
    "TankmanLocation", 
    "TankmenChangeDataProvider", 
    "TankmenDataProvider", 
    "ToggleGroupType", 
    "VEHICLE_LOCATION_IN_HANGAR", 
    "VEHICLE_TAGS", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "VehiclesDataProvider", 
    "_BonusSkillsMixin", 
    "_ItemCallProxy", 
    "_RecruitBonusSkillsWrapper", 
    "_TankmanBonusSkillsWrapper", 
    "_TankmenSortCriteriaMixin", 
    "checkForTags", 
    "crew_junk_convert_helper", 
    "dependency", 
    "getDocGroupValues", 
    "getFullUserName", 
    "getRentCriteria", 
    "namedtuple", 
    "nations", 
    "operator", 
    "random", 
    "recruit_helper", 
    "tankmen"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onProviderDataChanged", 
    "initialItemsCount", 
    "itemsCount", 
    "reinit", 
    "subscribe", 
    "unsubscribe", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider._onProviderDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.initialItemsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.itemsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getConditionSortCriteria", 
    "_getFilterByPersonalDataTypeCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "_removeCurrentItemCriteria", 
    "reinit"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getConditionSortCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getFilterByPersonalDataTypeCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getFiltersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getInitialFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getSortKeyCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._itemsGetter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._removeCurrentItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "Document", 
    "_getConditionSortCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "_removeCurrentItemCriteria", 
    "reinit", 
    "tankman"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider.Document

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Document(icon, firstName, lastName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._getConditionSortCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._getFiltersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._getInitialFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._getSortKeyCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._itemsGetter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._removeCurrentItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.filter.data_providers.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_getConditionSortCriteria", 
    "_getFilterCriteria", 
    "_getFilteredItems", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getInitialItems", 
    "_getSortCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "_sort", 
    "initialItemsCount", 
    "items", 
    "itemsCache", 
    "itemsCount", 
    "reinit", 
    "update", 
    "updateRoot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getConditionSortCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getFilteredItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getFiltersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getInitialFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getInitialItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getSortCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getSortKeyCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._itemsGetter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._sort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filteredItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.initialItemsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.itemsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.updateRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.GRADE_ELITE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

elite

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.GRADE_PREMIUM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

premium

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.filter.data_providers.GRADE_PRIMARY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

primary

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.IItemsCache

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

### gui.impl.lobby.crew.filter.data_providers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getFilterByInBarracksCriteria", 
    "_getFilterByIsJunkCriteria", 
    "_getFiltersList", 
    "_itemsGetter"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin", 
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider._getFilterByInBarracksCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider._getFilterByIsJunkCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider._getFiltersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider._itemsGetter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.MentorDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_MentorDataProvider__nation", 
    "_MentorDataProvider__tankmanID", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "_locationStateKey", 
    "reinit"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._getFiltersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.MentorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._getInitialFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.MentorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._getSortKeyCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.MentorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._itemsGetter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.MentorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._locationStateKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.MentorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.MentorDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.MentorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA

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

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_RecruitsChangeDataProvider__role", 
    "_RecruitsChangeDataProvider__tankman", 
    "_RecruitsChangeDataProvider__vehicle", 
    "_getInitialFilterCriteria", 
    "_getSortKeyCriteria", 
    "_getWrapper", 
    "_itemsGetter", 
    "reinit", 
    "role", 
    "tankman", 
    "vehicle"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin", 
    "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider._getInitialFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider._getSortKeyCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider._getWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider._itemsGetter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getConditionSortCriteria", 
    "_getFilterByLocationCriteria", 
    "_getFilterByNations", 
    "_getFilterByRoles", 
    "_getFiltersList", 
    "_getSearchCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "newItemsCount"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getConditionSortCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getFilterByLocationCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getFilterByNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getFilterByRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getFiltersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getSearchCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getSortKeyCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._itemsGetter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider.newItemsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.RequestCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.crew.filter.data_providers.RequestCriteria.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.crew.filter.data_providers.RequestCriteria.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.crew.filter.data_providers.RequestCriteria.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.crew.filter.data_providers.RequestCriteria.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.crew.filter.data_providers.SortHeap

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "getSortedList", 
    "pop", 
    "push", 
    "rebuild", 
    "remove", 
    "updateRoot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.SortHeap.getSortedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.SortHeap"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.SortHeap.pop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.SortHeap"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.SortHeap.push

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.SortHeap"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.SortHeap.rebuild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.SortHeap"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.SortHeap.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.SortHeap"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.SortHeap.updateRoot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.SortHeap"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.Tankman

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 136, 
  "attribute_names": [
    "NO_VEHICLE_INV_ID", 
    "ROLES", 
    "TANKMEN_ROLES_ORDER", 
    "_NON_COMMANDER_SKILLS", 
    "_Tankman__brotherhoodMarkedAsActive", 
    "_Tankman__descriptor", 
    "_Tankman__packSkill", 
    "_bonusSkills", 
    "_buildSkills", 
    "_buildSkillsMap", 
    "_combinedRoles", 
    "_comparator", 
    "_compare", 
    "_dismissedAt", 
    "_equippedSkinID", 
    "_invID", 
    "_isDismissed", 
    "_itemTypeID", 
    "_itemTypeName", 
    "_itemsCache", 
    "_nationID", 
    "_skills", 
    "_skillsMap", 
    "_skinID", 
    "_vehicleBonuses", 
    "_vehicleDescr", 
    "_vehicleInvID", 
    "_vehicleNativeDescr", 
    "_vehicleSlotIdx", 
    "allSkillsLearned", 
    "availableSkills", 
    "bigIconDynAccessorWithSkin", 
    "bonusRoles", 
    "bonusSkills", 
    "bonusSkillsCount", 
    "bonusSkillsCountByRole", 
    "bonusSkillsLevels", 
    "bonusSlotsLevels", 
    "brotherhoodIsActive", 
    "buildBonusSkills", 
    "canHaveBoosterBonus", 
    "canLearnSkills", 
    "canUseSkillsInCurrentVehicle", 
    "combinedRoles", 
    "crewLevelIncrease", 
    "currentVehicleSkillsEfficiency", 
    "descriptor", 
    "dismissedAt", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "efficiencyRoleLevel", 
    "extensionLessIcon", 
    "extensionLessIconRank", 
    "firstUserName", 
    "freeSkills", 
    "freeSkillsCount", 
    "freeSkillsNames", 
    "fullUserName", 
    "getDescription", 
    "getExtensionLessIconWithSkin", 
    "getFullUserNameWithSkin", 
    "getKpi", 
    "getNextLevelXpCost", 
    "getNextSkillXpCost", 
    "getPossibleSkills", 
    "getPossibleSkillsByRole", 
    "getVehicle", 
    "hasLowEfficiencyOnCurrentVehicle", 
    "hasNewSkill", 
    "hasSkillToLearn", 
    "icon", 
    "iconRank", 
    "invID", 
    "isDismissed", 
    "isFemale", 
    "isInNativeTank", 
    "isInPremiumTank", 
    "isInSkin", 
    "isInTank", 
    "isLockedByVehicle", 
    "isMaxCurrentVehicleSkillsEfficiency", 
    "isMaxRoleEfficiency", 
    "isMaxRoleLevel", 
    "isMaxSkillEfficiency", 
    "isRestorable", 
    "isSearchableByName", 
    "isSearchableBySkinName", 
    "isUntrained", 
    "itemTypeID", 
    "itemTypeName", 
    "lastUserName", 
    "loreDescription", 
    "maxSkillsCount", 
    "nationID", 
    "nativeTankRealRoleLevel", 
    "newBonusSkillsCountByRole", 
    "newFreeSkillsCount", 
    "newSkillsCount", 
    "rankUserName", 
    "realRoleLevel", 
    "rebuildSkills", 
    "role", 
    "roleLevel", 
    "roleUserName", 
    "roles", 
    "rolesInNativeVehicle", 
    "selectedFreeSkillsCount", 
    "setBrotherhoodActivity", 
    "setCombinedRoles", 
    "skillAlreadyLearned", 
    "skillIsInProgress", 
    "skillRoles", 
    "skills", 
    "skillsCount", 
    "skillsEfficiency", 
    "skillsEfficiencyXP", 
    "skillsInProgress", 
    "skillsLevels", 
    "skillsMap", 
    "skin", 
    "skinID", 
    "updateBonusesFromVehicle", 
    "vehicleBonuses", 
    "vehicleDescr", 
    "vehicleInvID", 
    "vehicleNativeDescr", 
    "vehicleNativeType", 
    "vehicleSlotIdx"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.ROLES

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman._Tankman__packSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman._buildSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman._buildSkillsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman._equippedSkinID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.allSkillsLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.availableSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.bigIconDynAccessorWithSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.bonusRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSlotsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.brotherhoodIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.buildBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.canHaveBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.canLearnSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.canUseSkillsInCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.Tankman.combinedRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.crewLevelIncrease

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.currentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.Tankman.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.dismissedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.efficiencyRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.extensionLessIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.extensionLessIconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.firstUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.freeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.freeSkillsNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.fullUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.getExtensionLessIconWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.getFullUserNameWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.getKpi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.getNextLevelXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.getNextSkillXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.getPossibleSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.getPossibleSkillsByRole

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.Tankman.hasLowEfficiencyOnCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.Tankman.hasNewSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.hasSkillToLearn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.iconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.isDismissed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.isFemale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.isInNativeTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.isInPremiumTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.isInSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.isInTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.isLockedByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.Tankman.isMaxRoleEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.isMaxRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.isMaxSkillEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.isSearchableByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.isSearchableBySkinName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.isUntrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.lastUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.loreDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.nativeTankRealRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.newBonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.newSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.rankUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.realRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.rebuildSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.roleUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.roles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.rolesInNativeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.Tankman.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.setBrotherhoodActivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.setCombinedRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, combinedRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillAlreadyLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillIsInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillsEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillsInProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillsMap

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.skin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.skinID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.updateBonusesFromVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleBonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleInvID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleNativeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleNativeType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleSlotIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.TankmanLocation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DISMISSED", 
    "INBARRACKS", 
    "INTANK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmanLocation._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmanLocation"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_TankmenChangeDataProvider__reorderRoles", 
    "_TankmenChangeDataProvider__role", 
    "_TankmenChangeDataProvider__rolesOrder", 
    "_TankmenChangeDataProvider__tankman", 
    "_TankmenChangeDataProvider__vehicle", 
    "_getFilterByLocationCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getInitialItems", 
    "_getSortKeyCriteria", 
    "_getWrapper", 
    "_itemsGetter", 
    "_locationStateKey", 
    "reinit", 
    "role", 
    "tankman", 
    "vehicle"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin", 
    "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._TankmenChangeDataProvider__reorderRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requiredRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getFilterByLocationCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getFiltersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getInitialFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getInitialItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getSortKeyCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._itemsGetter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._locationStateKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_TankmenDataProvider__applyFilters", 
    "_getConditionSortCriteria", 
    "_getDismissedTankmen", 
    "_getFilterByLocationCriteria", 
    "_getFilterByNationCriteria", 
    "_getFilterByTankmanRoleCriteria", 
    "_getFilterByVehicleCDCriteria", 
    "_getFilterByVehicleGradeCriteria", 
    "_getFilterByVehicleTierCriteria", 
    "_getFilterByVehicleTypeCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getInventoryTankmen", 
    "_getSearchCriteria", 
    "_itemsGetter", 
    "_locationStateKey", 
    "reinit", 
    "tankmenInBarracksCount"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin", 
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._TankmenDataProvider__applyFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getConditionSortCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getDismissedTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByLocationCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByNationCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByTankmanRoleCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByVehicleCDCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByVehicleGradeCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByVehicleTierCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByVehicleTypeCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFiltersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getInitialFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getInventoryTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getSearchCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._itemsGetter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._locationStateKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider.tankmenInBarracksCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.ToggleGroupType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DEFAULT", 
    "LOCATION", 
    "NATION", 
    "PERSONALDATATYPE", 
    "TANKMANKIND", 
    "TANKMANROLE", 
    "VEHICLECD", 
    "VEHICLEGRADE", 
    "VEHICLETIER", 
    "VEHICLETYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.ToggleGroupType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.ToggleGroupType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.VEHICLE_LOCATION_IN_HANGAR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

in_hangar

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.crew.filter.data_providers.VEHICLE_TAGS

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

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_getConditionSortCriteria", 
    "_getFilterByVehicleGradeCriteria", 
    "_getFilterByVehicleLocationCriteria", 
    "_getFilterByVehicleTierCriteria", 
    "_getFilterByVehicleTypeCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getSearchCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "items", 
    "reinit", 
    "tankman", 
    "updateRoot", 
    "vehicle"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getConditionSortCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFilterByVehicleGradeCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFilterByVehicleLocationCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFilterByVehicleTierCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFilterByVehicleTypeCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFiltersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getInitialFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getSearchCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getSortKeyCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._itemsGetter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.updateRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getWrapper", 
    "items", 
    "reinit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin._getWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers._ItemCallProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_proxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers._ItemCallProxy._proxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers._ItemCallProxy"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers._RecruitBonusSkillsWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getFakeTankman"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers._ItemCallProxy"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers._RecruitBonusSkillsWrapper.getFakeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers._RecruitBonusSkillsWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers._TankmanBonusSkillsWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "bonusSkills"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers._ItemCallProxy"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers._TankmanBonusSkillsWrapper.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers._TankmanBonusSkillsWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getSortKeyCriteria"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin._getSortKeyCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.data_providers.checkForTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vTags, tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.getDocGroupValues

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.getFullUserName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, firstNameID, lastNameID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.getRentCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.data_providers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.crew.filter.data_providers.MentorDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.MentorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.MentorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.MentorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.MentorDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.MentorDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._locationStateKey (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.MentorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.MentorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers - **IMPORTS** -> gui.server_events.recruit_helper (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers - **IMPORTS** -> random (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider.role (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider._getWrapper (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.itemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.updateRoot (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._sort (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.items (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getInitialItems (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.initialItemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getFilteredItems (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers - **IMPORTS** -> items.crew_junk_convert_helper (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.data_providers - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.skillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.isRestorable (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.isInNativeTank (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.hasNewSkill (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.getVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.skin (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.combinedRoles (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleDescr (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.iconRank (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.firstUserName (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.loreDescription (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.isInSkin (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.role (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.nationID (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.getDescription (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.skinID (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.lastUserName (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.freeSkills (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.isUntrained (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.roles (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.skillRoles (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.skills (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.skillsInProgress (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman._equippedSkinID (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.invID (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.roleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.isSearchableByName (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.ROLES (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.availableSkills (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.rankUserName (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.skillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.isInTank (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.dismissedAt (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.descriptor (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.canLearnSkills (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.newSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.getKpi (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.isDismissed (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman._buildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.bonusRoles (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleInvID (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.rebuildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.realRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.roleUserName (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.icon (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.skillsMap (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman._compare (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.isFemale (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.fullUserName (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.Tankman.earnedSkills (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider.Document (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._removeCurrentItemCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmanLocation - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.TankmanLocation - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmanLocation._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.itemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.initialItemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider._onProviderDataChanged (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByLocationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._TankmenDataProvider__applyFilters (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._locationStateKey (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByVehicleTypeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider.tankmenInBarracksCount (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByTankmanRoleCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getDismissedTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByVehicleCDCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByVehicleTierCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByNationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getInventoryTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByVehicleGradeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getSearchCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getFilterByLocationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._locationStateKey (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getWrapper (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getInitialItems (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._TankmenChangeDataProvider__reorderRoles (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider.role (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.data_providers.ToggleGroupType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.ToggleGroupType - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.ToggleGroupType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getFilterByNations (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider.newItemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getFilterByLocationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getSearchCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getFilterByRoles (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFilterByVehicleTypeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getSearchCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.updateRoot (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFilterByVehicleTierCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFilterByVehicleLocationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.items (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFilterByVehicleGradeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._removeCurrentItemCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getFilterByPersonalDataTypeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RequestCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.RequestCriteria - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RequestCriteria - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RequestCriteria - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.RequestCriteria.getConditions (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RequestCriteria - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.RequestCriteria.conditions (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers._ItemCallProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers._ItemCallProxy - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers._ItemCallProxy._proxy (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.SortHeap - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.SortHeap - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.SortHeap.rebuild (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.SortHeap - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.SortHeap.pop (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.SortHeap - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.SortHeap.remove (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.SortHeap - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.SortHeap.push (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.SortHeap - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.SortHeap.updateRoot (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.SortHeap - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.SortHeap.getSortedList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers._RecruitBonusSkillsWrapper - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers._ItemCallProxy (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers._RecruitBonusSkillsWrapper - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers._RecruitBonusSkillsWrapper.getFakeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.data_providers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin._getWrapper (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin.items (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers._TankmanBonusSkillsWrapper - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers._ItemCallProxy (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers._TankmanBonusSkillsWrapper - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers._TankmanBonusSkillsWrapper.bonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.data_providers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider._getFilterByInBarracksCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider._getFilterByIsJunkCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.Event - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.data_providers.Event.clear (Runtime class dictionary)