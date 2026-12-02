# gui.shared.gui_items.Tankman

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.Tankman
- **Objects:** 231
- **Updated:** 2026-12-02 11:16:31

## Objects

### gui.shared.gui_items.Tankman

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/Tankman.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 96, 
  "attribute_names": [
    "BROTHERHOOD_SKILL_NAME", 
    "BaseBookConvertingFormatter", 
    "CrewTypes", 
    "Enum", 
    "GUIItem", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS_ORDER_INDEX", 
    "HasStrCD", 
    "IItemsCache", 
    "ITEM_TYPE_NAMES", 
    "ItemsCollection", 
    "MAP", 
    "MAX_ROLE_LEVEL", 
    "MAX_SKILL_LEVEL", 
    "NO_CREW_SKIN_ID", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "NPS", 
    "OrderedDict", 
    "R", 
    "RRLBonuses", 
    "RealRoleLevel", 
    "SKILLS", 
    "SKILLS_BY_ROLES", 
    "SKILLS_BY_ROLES_ORDERED", 
    "SKILLS_BY_ROLES_ST", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SkillEquipment", 
    "SkinInvData", 
    "TANKMEN_ROLES_ORDER_DICT", 
    "Tankman", 
    "TankmenCollection", 
    "TankmenComparator", 
    "Target", 
    "UNLEARNABLE_SKILLS", 
    "_boostSkill", 
    "_getSkillLevelWithIncrease", 
    "absolute_import", 
    "backport", 
    "calculateRankID", 
    "calculateRoleLevel", 
    "chain", 
    "cmp", 
    "collectKpi", 
    "copy", 
    "crewMemberRealSkillLevel", 
    "dependency", 
    "division", 
    "findFirst", 
    "getBarracksIconPath", 
    "getBattleBooster", 
    "getBigIconPath", 
    "getCrewSkinIconBig", 
    "getDynIconName", 
    "getExtensionLessIconName", 
    "getFirstUserName", 
    "getFullUserName", 
    "getIconName", 
    "getLastUserName", 
    "getLoreDescr", 
    "getRankIconName", 
    "getRankUserName", 
    "getRoleUserName", 
    "getSkillStates", 
    "getSpecialIconPath", 
    "getTankmanSkill", 
    "i18n", 
    "isSkillLearnt", 
    "iteritems", 
    "lfilter", 
    "listvalues", 
    "namedtuple", 
    "nationSortKeyByIndex", 
    "range", 
    "replaceHyphenToUnderscore", 
    "skills_constants", 
    "sortTankmanRoles", 
    "tankmanPersonalSkillLevel", 
    "tankmen", 
    "tankmen_cfg", 
    "time", 
    "typing", 
    "vehicles", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.BROTHERHOOD_SKILL_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

brotherhood

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.BaseBookConvertingFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BaseBookConvertingFormatter__crewBooks", 
    "getTextMessage", 
    "setCrewBooks", 
    "sortCrewBooks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.BaseBookConvertingFormatter.getTextMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.BaseBookConvertingFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.gui_items.Tankman.BaseBookConvertingFormatter.setCrewBooks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewBooks, itemsCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.BaseBookConvertingFormatter"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.BaseBookConvertingFormatter.sortCrewBooks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.BaseBookConvertingFormatter"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.CrewTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CREW_AVAILABLE_SKILLS", 
    "CURRENT", 
    "SKILL_100", 
    "SKILL_50", 
    "SKILL_75"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Enum"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Enum"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.GUIItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_compare", 
    "_intCD", 
    "_strCD", 
    "innationID", 
    "intCD", 
    "intCDO", 
    "itemTypeID", 
    "itemTypeName", 
    "itemsFactory", 
    "nationID", 
    "nationName", 
    "nationUserName", 
    "strCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.GUIItem._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.GUIItem.innationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.GUIItem.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.GUIItem.intCDO

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.GUIItem.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.GUIItem.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.GUIItem.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.GUIItem.nationName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.GUIItem.nationUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.GUIItem.strCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.HasStrCD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "strCD", 
    "strCompactDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.HasStrCD.strCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.HasStrCD"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.IItemsCache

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Tankman.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.shared.gui_items.Tankman.ItemsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.ItemsCollection.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.ItemsCollection"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.MAX_ROLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.MAX_SKILL_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.NO_CREW_SKIN_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.NO_SLOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.NO_TANKMAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.NPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BONUS_SKILL_ENABLING_FREQUENCY", 
    "MAX_BONUS_SKILLS_PER_ROLE", 
    "MAX_MAJOR_PERKS"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.OrderedDict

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.Tankman.RRLBonuses

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

RRLBonuses(commBonus, brothersBonus, eqsBonus, optDevsBonus, penalty)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "brothersBonus", 
    "commBonus", 
    "eqsBonus", 
    "optDevsBonus", 
    "penalty"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.RRLBonuses._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.RRLBonuses._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new RRLBonuses object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.RRLBonuses._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new RRLBonuses object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.RRLBonuses.brothersBonus

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.RRLBonuses.commBonus

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.RRLBonuses.eqsBonus

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.RRLBonuses.optDevsBonus

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.RRLBonuses.penalty

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.RealRoleLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "bonuses", 
    "lvl"
  ], 
  "bases": [
    "gui.shared.gui_items.Tankman.RealRoleLevel"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.RealRoleLevel.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.RealRoleLevel"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.RealRoleLevel.lvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.RealRoleLevel"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.SKILLS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BROTHERHOOD", 
    "CAMOUFLAGE", 
    "COMMANDER_ENEMY_SHOT_PREDICTOR", 
    "COMMANDER_SIXTH_SENSE", 
    "COMMANDER_TUTOR", 
    "DRIVER_BAD_ROADS_KING", 
    "GUNNER_ARMORER", 
    "GUNNER_RANCOROUS", 
    "REPAIR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.SKILL_EFFICIENCY_UNTRAINED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.SkillEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_readConfig", 
    "perkLevelMultiplier", 
    "skillName", 
    "updateCrewSkill"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.SkillEquipment._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.SkillEquipment"
}

**Additional Topics:** Crew and Skills, User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.Tankman.SkillEquipment.updateCrewSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.SkillEquipment"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.SkinInvData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ITEMS", 
    "OUTFITS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.ROLES

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman._Tankman__packSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman._buildSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman._buildSkillsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman._equippedSkinID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.allSkillsLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.availableSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.bigIconDynAccessorWithSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.bonusRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.bonusSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.bonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.bonusSlotsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.brotherhoodIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.buildBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.canHaveBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.canLearnSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.canUseSkillsInCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.Tankman.Tankman.combinedRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.crewLevelIncrease

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.currentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.Tankman.Tankman.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### gui.shared.gui_items.Tankman.Tankman.dismissedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.efficiencyRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.extensionLessIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.extensionLessIconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.firstUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.freeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.freeSkillsNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.fullUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.getExtensionLessIconWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.gui_items.Tankman.Tankman.getFullUserNameWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.getKpi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.getNextLevelXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.getNextSkillXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.getPossibleSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.getPossibleSkillsByRole

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Tankman.Tankman.hasLowEfficiencyOnCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Tankman.Tankman.hasNewSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.hasSkillToLearn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.iconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.isDismissed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.isFemale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.isInNativeTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.isInPremiumTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.Tankman.Tankman.isInSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.isInTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.isLockedByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Tankman.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.Tankman.Tankman.isMaxRoleEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.isMaxRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.isMaxSkillEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.isSearchableByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.isSearchableBySkinName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.isUntrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.lastUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.loreDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.nativeTankRealRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.newBonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.newSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.rankUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.realRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.rebuildSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.roleUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.roles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.rolesInNativeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Tankman.Tankman.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.setBrotherhoodActivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.setCombinedRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, combinedRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.skillAlreadyLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.skillIsInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.skillRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.skillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.skillsEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.skillsInProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.skillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.skillsMap

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.skin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.skinID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Tankman.updateBonusesFromVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Tankman.Tankman.vehicleBonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Tankman.Tankman.vehicleDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Vehicles

### gui.shared.gui_items.Tankman.Tankman.vehicleInvID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Tankman.Tankman.vehicleNativeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Tankman.Tankman.vehicleNativeType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Tankman.Tankman.vehicleSlotIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.Tankman.TankmenCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_filterItem"
  ], 
  "bases": [
    "gui.shared.gui_items.ItemsCollection"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.TankmenCollection._filterItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.TankmenCollection"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.TankmenComparator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Target

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT", 
    "SKILLS_TRAINING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.Target._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.Target"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman._boostSkill

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crew, skillName, tankmenSkillLevels, booster)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman._getSkillLevelWithIncrease

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (booster, skillLevel, tankman)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.calculateRankID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.calculateRoleLevel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.chain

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.chain"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.chain"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.collectKpi

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.crewMemberRealSkillLevel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.getBarracksIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, iconID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface, Vehicles

### gui.shared.gui_items.Tankman.getBattleBooster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, skillName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.gui_items.Tankman.getBigIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, iconID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface, Vehicles

### gui.shared.gui_items.Tankman.getCrewSkinIconBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iconID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.getDynIconName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iconName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.getExtensionLessIconName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, iconID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.gui_items.Tankman.getFirstUserName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, firstNameID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.getFullUserName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, firstNameID, lastNameID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.getIconName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, iconID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.getLastUserName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, lastNameID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.getLoreDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (group, nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.getRankIconName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, rankID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.getRankUserName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, rankID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.getRoleUserName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (role)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.getSkillStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName, skillRole, tankman, tdescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.getSpecialIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, iconID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface, Vehicles

### gui.shared.gui_items.Tankman.getTankmanSkill

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.isSkillLearnt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.lfilter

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.nationSortKeyByIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (index)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.range"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.range"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Tankman.range"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.range"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.range"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.range"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.replaceHyphenToUnderscore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.sortTankmanRoles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roles, rolesOrder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.Tankman.tankmanPersonalSkillLevel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.Tankman.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.shared.gui_items.Tankman - **IMPORTS** -> items.tankmen_cfg (Runtime module namespace reference)
- gui.shared.gui_items.Tankman.SkillEquipment - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- gui.shared.gui_items.Tankman.SkillEquipment - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.SkillEquipment.updateCrewSkill (Runtime class dictionary)
- gui.shared.gui_items.Tankman.SkillEquipment - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.SkillEquipment._readConfig (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Tankman.Enum - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Enum._member_type_ (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Enum - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Enum._convert (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.gui_items.Tankman.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.shared.gui_items.Tankman.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.OrderedDict.keys (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.OrderedDict.iteritems (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.OrderedDict.update (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.OrderedDict.pop (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.OrderedDict.move_to_end (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.OrderedDict.popitem (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.OrderedDict.copy (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.OrderedDict.iterkeys (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.OrderedDict.fromkeys (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.OrderedDict.setdefault (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.OrderedDict.items (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.OrderedDict.clear (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.OrderedDict.values (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.OrderedDict.itervalues (Runtime class dictionary)
- gui.shared.gui_items.Tankman.BaseBookConvertingFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Tankman.BaseBookConvertingFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.BaseBookConvertingFormatter.getTextMessage (Runtime class dictionary)
- gui.shared.gui_items.Tankman.BaseBookConvertingFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.BaseBookConvertingFormatter.setCrewBooks (Runtime class dictionary)
- gui.shared.gui_items.Tankman.BaseBookConvertingFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.BaseBookConvertingFormatter.sortCrewBooks (Runtime class dictionary)
- gui.shared.gui_items.Tankman.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Tankman.chain - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.chain.from_iterable (Runtime class dictionary)
- gui.shared.gui_items.Tankman.chain - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.chain.next (Runtime class dictionary)
- gui.shared.gui_items.Tankman - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.Tankman.TankmenCollection - **INHERITS** -> gui.shared.gui_items.ItemsCollection (Runtime class __bases__)
- gui.shared.gui_items.Tankman.TankmenCollection - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.TankmenCollection._filterItem (Runtime class dictionary)
- gui.shared.gui_items.Tankman - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.shared.gui_items.Tankman.SkinInvData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Tankman.Target - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.shared.gui_items.Tankman.Target - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Target._member_type_ (Runtime class dictionary)
- gui.shared.gui_items.Tankman.RRLBonuses - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.Tankman.RRLBonuses - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.RRLBonuses.brothersBonus (Runtime property descriptor)
- gui.shared.gui_items.Tankman.RRLBonuses - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.RRLBonuses._make (Runtime class dictionary)
- gui.shared.gui_items.Tankman.RRLBonuses - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.RRLBonuses.eqsBonus (Runtime property descriptor)
- gui.shared.gui_items.Tankman.RRLBonuses - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.RRLBonuses._replace (Runtime class dictionary)
- gui.shared.gui_items.Tankman.RRLBonuses - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.RRLBonuses._asdict (Runtime class dictionary)
- gui.shared.gui_items.Tankman.RRLBonuses - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.RRLBonuses.penalty (Runtime property descriptor)
- gui.shared.gui_items.Tankman.RRLBonuses - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.RRLBonuses.optDevsBonus (Runtime property descriptor)
- gui.shared.gui_items.Tankman.RRLBonuses - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.RRLBonuses.commBonus (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.skillsCount (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.isRestorable (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.isInNativeTank (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.hasNewSkill (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.getVehicle (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.skin (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.combinedRoles (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.vehicleDescr (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.iconRank (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.firstUserName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.loreDescription (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.isInSkin (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.role (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.nationID (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.getDescription (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.skinID (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.lastUserName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.freeSkills (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.isUntrained (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.roles (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.skillRoles (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.skills (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.skillsInProgress (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman._equippedSkinID (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.invID (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.roleLevel (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.isSearchableByName (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.ROLES (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.availableSkills (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.rankUserName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.skillsLevels (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.isInTank (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.dismissedAt (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.descriptor (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.canLearnSkills (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.newSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.getKpi (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.isDismissed (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman._buildSkills (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.bonusRoles (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.vehicleInvID (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.rebuildSkills (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.realRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.roleUserName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.icon (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.bonusSkills (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.skillsMap (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman._compare (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.isFemale (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.fullUserName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.Tankman.earnedSkills (Runtime property descriptor)
- gui.shared.gui_items.Tankman.ItemsCollection - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.gui_items.Tankman.ItemsCollection - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.ItemsCollection.filter (Runtime class dictionary)
- gui.shared.gui_items.Tankman.HasStrCD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Tankman.HasStrCD - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.HasStrCD.strCD (Runtime property descriptor)
- gui.shared.gui_items.Tankman.TankmenComparator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Tankman - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.Tankman - **IMPORTS** -> items.components.skills_constants (Runtime module namespace reference)
- gui.shared.gui_items.Tankman.GUIItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Tankman.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.GUIItem.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.GUIItem.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.Tankman.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.GUIItem.nationName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.GUIItem.strCD (Runtime property descriptor)
- gui.shared.gui_items.Tankman.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.GUIItem.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.GUIItem.intCD (Runtime property descriptor)
- gui.shared.gui_items.Tankman.GUIItem - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.GUIItem._compare (Runtime class dictionary)
- gui.shared.gui_items.Tankman.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.GUIItem.intCDO (Runtime property descriptor)
- gui.shared.gui_items.Tankman.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.GUIItem.nationID (Runtime property descriptor)
- gui.shared.gui_items.Tankman.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.GUIItem.innationID (Runtime property descriptor)
- gui.shared.gui_items.Tankman - **IMPORTS** -> time (Runtime module namespace reference)
- gui.shared.gui_items.Tankman.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.Tankman.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.Tankman.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.Tankman.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.Tankman.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.Tankman.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.Tankman.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.Tankman.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.Tankman - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.Tankman.SKILLS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.Tankman.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.Tankman - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.Tankman - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.Tankman.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.shared.gui_items.Tankman.range - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.range.count (Runtime class dictionary)
- gui.shared.gui_items.Tankman.range - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.range.index (Runtime class dictionary)
- gui.shared.gui_items.Tankman.range - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.range.stop (Runtime property descriptor)
- gui.shared.gui_items.Tankman.range - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.range.start (Runtime property descriptor)
- gui.shared.gui_items.Tankman.range - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.range.step (Runtime property descriptor)
- gui.shared.gui_items.Tankman.range - **DECLARES_METHOD** -> gui.shared.gui_items.Tankman.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.gui_items.Tankman.CrewTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Tankman.RealRoleLevel - **INHERITS** -> gui.shared.gui_items.Tankman.RealRoleLevel (Runtime class __bases__)
- gui.shared.gui_items.Tankman.RealRoleLevel - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.RealRoleLevel.bonuses (Runtime property descriptor)
- gui.shared.gui_items.Tankman.RealRoleLevel - **DECLARES_PROPERTY** -> gui.shared.gui_items.Tankman.RealRoleLevel.lvl (Runtime property descriptor)