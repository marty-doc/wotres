# items.components.tankmen_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/items.components.tankmen_components
- **Objects:** 66
- **Updated:** 2026-12-02 11:20:12

## Objects

### items.components.tankmen_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/components/tankmen_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "GROUP_TAG", 
    "LOG_ERROR", 
    "LoreComponent", 
    "LoreGroupComponent", 
    "NationConfig", 
    "NationGroup", 
    "Rank", 
    "RanksSet", 
    "RoleRanks", 
    "SPECIAL_CREW_TAG", 
    "SPECIAL_VOICE_TAG", 
    "SoftException", 
    "absolute_import", 
    "component_constants", 
    "legacy_stuff", 
    "skills_constants", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.GROUP_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "PASSPORT_REPLACEMENT_FORBIDDEN", 
    "RANGE", 
    "RESTRICTIONS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.LoreComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "NATION_SECTION", 
    "SECTION", 
    "_LoreComponent__DEFAULT", 
    "addDescrForGroup", 
    "addNationDescrForGroup", 
    "descr_by_group", 
    "getLoreDescrForGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.LoreComponent.addDescrForGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.LoreComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.LoreComponent.addNationDescrForGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, naiton, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.LoreComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.LoreComponent.getLoreDescrForGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.LoreComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.LoreGroupComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "addDescrForNation", 
    "descr_by_nation", 
    "getDescrForNation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.LoreGroupComponent.addDescrForNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nation, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.LoreGroupComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.LoreGroupComponent.getDescrForNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.LoreGroupComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.NationConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_NationConfig__firstNames", 
    "_NationConfig__icons", 
    "_NationConfig__lastNames", 
    "_NationConfig__name", 
    "_NationConfig__normalGroups", 
    "_NationConfig__premiumGroups", 
    "_NationConfig__ranks", 
    "_NationConfig__roleRanks", 
    "firstNames", 
    "getExtensionLessIcon", 
    "getFirstName", 
    "getGroups", 
    "getIcon", 
    "getLastName", 
    "getRank", 
    "getRoleRanks", 
    "hasFirstName", 
    "hasIcon", 
    "hasLastName", 
    "icons", 
    "lastNames", 
    "normalGroups", 
    "premiumGroups", 
    "ranks", 
    "roleRanks"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### items.components.tankmen_components.NationConfig.firstNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### items.components.tankmen_components.NationConfig.getExtensionLessIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.NationConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### items.components.tankmen_components.NationConfig.getFirstName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.NationConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### items.components.tankmen_components.NationConfig.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.NationConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### items.components.tankmen_components.NationConfig.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.NationConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### items.components.tankmen_components.NationConfig.getLastName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.NationConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### items.components.tankmen_components.NationConfig.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.NationConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### items.components.tankmen_components.NationConfig.getRoleRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.NationConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### items.components.tankmen_components.NationConfig.hasFirstName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.NationConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### items.components.tankmen_components.NationConfig.hasIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.NationConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### items.components.tankmen_components.NationConfig.hasLastName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.NationConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### items.components.tankmen_components.NationConfig.icons

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### items.components.tankmen_components.NationConfig.lastNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### items.components.tankmen_components.NationConfig.normalGroups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### items.components.tankmen_components.NationConfig.premiumGroups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### items.components.tankmen_components.NationConfig.ranks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### items.components.tankmen_components.NationConfig.roleRanks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### items.components.tankmen_components.NationGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_NationGroup__firstNamesIDs", 
    "_NationGroup__groupID", 
    "_NationGroup__iconsIDs", 
    "_NationGroup__isFemales", 
    "_NationGroup__lastNamesIDs", 
    "_NationGroup__name", 
    "_NationGroup__notInShop", 
    "_NationGroup__roles", 
    "_NationGroup__tags", 
    "_NationGroup__weight", 
    "firstNames", 
    "firstNamesList", 
    "groupID", 
    "icons", 
    "iconsList", 
    "isFemales", 
    "isUnique", 
    "lastNames", 
    "lastNamesList", 
    "name", 
    "notInShop", 
    "roles", 
    "rolesList", 
    "tags", 
    "weight"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.NationGroup.firstNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.NationGroup.firstNamesList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.NationGroup.groupID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.NationGroup.icons

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.NationGroup.iconsList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.NationGroup.isFemales

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.NationGroup.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.NationGroup.lastNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.NationGroup.lastNamesList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.NationGroup.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.NationGroup.notInShop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### items.components.tankmen_components.NationGroup.roles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.NationGroup.rolesList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.NationGroup.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.NationGroup.weight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.Rank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_Rank__i18n", 
    "_Rank__icon", 
    "_Rank__name", 
    "icon", 
    "name", 
    "userString"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.Rank.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.Rank"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.Rank.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.Rank"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.Rank.userString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.Rank"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.RanksSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_RanksSet__rankIDsByNames", 
    "_RanksSet__ranks", 
    "add", 
    "generator", 
    "getIDByName", 
    "getRankByID", 
    "getRankByName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.RanksSet.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.RanksSet"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.RanksSet.generator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.RanksSet"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.RanksSet.getIDByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.RanksSet"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.RanksSet.getRankByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.RanksSet"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.RanksSet.getRankByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.RanksSet"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.RoleRanks

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_RoleRanks__ranks", 
    "commander", 
    "driver", 
    "getRankID", 
    "getRanksIDs", 
    "gunner", 
    "loader", 
    "radioman", 
    "setRanksIDs"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.RoleRanks.commander

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.RoleRanks"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.RoleRanks.driver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.RoleRanks"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.RoleRanks.getRankID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName, rankIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.RoleRanks"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.RoleRanks.getRanksIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.RoleRanks"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.RoleRanks.gunner

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.RoleRanks"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.RoleRanks.loader

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.RoleRanks"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.RoleRanks.radioman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.RoleRanks"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.RoleRanks.setRanksIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName, roleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.tankmen_components.RoleRanks"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.SPECIAL_CREW_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ALL", 
    "DARJEELING_CREW", 
    "HIPPO_CREW", 
    "HW25_CREW", 
    "HW25_CREW_CN", 
    "LEOPON_CREW", 
    "MIHO", 
    "MIKA_CREW", 
    "OFFSPRING", 
    "SABATON", 
    "WITCHES_CREW", 
    "YHA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.SPECIAL_VOICE_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ALICE", 
    "ALL", 
    "BATTLE_OF_BLOGGERS", 
    "BATTLE_OF_BLOGGERS_2021", 
    "BPH_2022", 
    "BP_12_M", 
    "BP_13", 
    "BP_14_M", 
    "BP_15_M", 
    "BP_16_M", 
    "BP_17_DC_M", 
    "BP_18_M", 
    "BP_18_NM", 
    "BP_19_M", 
    "BP_20_M", 
    "BP_21_M", 
    "BP_21_NM", 
    "BP_H2", 
    "BP_H4", 
    "BP_H5", 
    "BP_H6", 
    "BUFFON", 
    "CELEBRITY_2021", 
    "CELEBRITY_2022", 
    "CELEBRITY_2023", 
    "CELEBRITY_2024", 
    "CELEBRITY_2025", 
    "CELEBRITY_2026", 
    "CELEBRITY_2027", 
    "CTM_24", 
    "CYGAN", 
    "DARJEELING", 
    "DAY_OF_COSMONAUTICS_21", 
    "EDELWEISS", 
    "ERIKA", 
    "ERWIN", 
    "FR_SPARK", 
    "G_I_JOE_2022", 
    "G_I_JOE_TWITCH_2021", 
    "HAND_OF_BLOOD", 
    "HW25_DA_KUN_CN", 
    "HW25_LU_JUN_CN", 
    "HW25_MAILAND", 
    "HW25_MOUZ_AKROBAT", 
    "HW25_PANCHEZHANG_CN", 
    "HW25_QUICKYBABY", 
    "HW25_SKILL4LTU", 
    "HW25_TITI_CN", 
    "JAGER_MAILAND", 
    "JAGER_MOUZAKROBAT", 
    "KEI", 
    "MARTY_VOLE", 
    "MIHO", 
    "MIKA", 
    "MT_LB_1", 
    "MT_LB_4", 
    "NAKAJIMA", 
    "NAMELESS", 
    "OFFSPRING", 
    "QUICKY_BABY", 
    "RACER", 
    "RACER_EN", 
    "SABATON", 
    "SABATON_2021", 
    "SKILL_4_LTU", 
    "TALKTOME_GOOSE", 
    "WHITE_TIGER_EVENT_2021", 
    "WHITE_TIGER_EVENT_2022", 
    "WHITE_TIGER_EVENT_2023", 
    "WHITE_TIGER_EVENT_2024", 
    "WITCHES_CREW", 
    "YHA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Vehicles

### items.components.tankmen_components.SoftException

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

## Relationships

- items.components.tankmen_components.SPECIAL_VOICE_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.tankmen_components.NationGroup - **INHERITS** -> items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.components.tankmen_components.NationGroup - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationGroup.weight (Runtime property descriptor)
- items.components.tankmen_components.NationGroup - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationGroup.tags (Runtime property descriptor)
- items.components.tankmen_components.NationGroup - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationGroup.firstNamesList (Runtime property descriptor)
- items.components.tankmen_components.NationGroup - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationGroup.isFemales (Runtime property descriptor)
- items.components.tankmen_components.NationGroup - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationGroup.notInShop (Runtime property descriptor)
- items.components.tankmen_components.NationGroup - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationGroup.lastNamesList (Runtime property descriptor)
- items.components.tankmen_components.NationGroup - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationGroup.lastNames (Runtime property descriptor)
- items.components.tankmen_components.NationGroup - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationGroup.rolesList (Runtime property descriptor)
- items.components.tankmen_components.NationGroup - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationGroup.iconsList (Runtime property descriptor)
- items.components.tankmen_components.NationGroup - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationGroup.name (Runtime property descriptor)
- items.components.tankmen_components.NationGroup - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationGroup.roles (Runtime property descriptor)
- items.components.tankmen_components.NationGroup - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationGroup.icons (Runtime property descriptor)
- items.components.tankmen_components.NationGroup - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationGroup.isUnique (Runtime property descriptor)
- items.components.tankmen_components.NationGroup - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationGroup.firstNames (Runtime property descriptor)
- items.components.tankmen_components.NationGroup - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationGroup.groupID (Runtime property descriptor)
- items.components.tankmen_components.LoreGroupComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.tankmen_components.LoreGroupComponent - **DECLARES_METHOD** -> items.components.tankmen_components.LoreGroupComponent.getDescrForNation (Runtime class dictionary)
- items.components.tankmen_components.LoreGroupComponent - **DECLARES_METHOD** -> items.components.tankmen_components.LoreGroupComponent.addDescrForNation (Runtime class dictionary)
- items.components.tankmen_components.RanksSet - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.tankmen_components.RanksSet - **DECLARES_METHOD** -> items.components.tankmen_components.RanksSet.generator (Runtime class dictionary)
- items.components.tankmen_components.RanksSet - **DECLARES_METHOD** -> items.components.tankmen_components.RanksSet.getRankByID (Runtime class dictionary)
- items.components.tankmen_components.RanksSet - **DECLARES_METHOD** -> items.components.tankmen_components.RanksSet.add (Runtime class dictionary)
- items.components.tankmen_components.RanksSet - **DECLARES_METHOD** -> items.components.tankmen_components.RanksSet.getIDByName (Runtime class dictionary)
- items.components.tankmen_components.RanksSet - **DECLARES_METHOD** -> items.components.tankmen_components.RanksSet.getRankByName (Runtime class dictionary)
- items.components.tankmen_components - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- items.components.tankmen_components.SPECIAL_CREW_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.tankmen_components.RoleRanks - **INHERITS** -> items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.components.tankmen_components.RoleRanks - **DECLARES_METHOD** -> items.components.tankmen_components.RoleRanks.getRanksIDs (Runtime class dictionary)
- items.components.tankmen_components.RoleRanks - **DECLARES_PROPERTY** -> items.components.tankmen_components.RoleRanks.driver (Runtime property descriptor)
- items.components.tankmen_components.RoleRanks - **DECLARES_METHOD** -> items.components.tankmen_components.RoleRanks.getRankID (Runtime class dictionary)
- items.components.tankmen_components.RoleRanks - **DECLARES_METHOD** -> items.components.tankmen_components.RoleRanks.setRanksIDs (Runtime class dictionary)
- items.components.tankmen_components.RoleRanks - **DECLARES_PROPERTY** -> items.components.tankmen_components.RoleRanks.loader (Runtime property descriptor)
- items.components.tankmen_components.RoleRanks - **DECLARES_PROPERTY** -> items.components.tankmen_components.RoleRanks.commander (Runtime property descriptor)
- items.components.tankmen_components.RoleRanks - **DECLARES_PROPERTY** -> items.components.tankmen_components.RoleRanks.radioman (Runtime property descriptor)
- items.components.tankmen_components.RoleRanks - **DECLARES_PROPERTY** -> items.components.tankmen_components.RoleRanks.gunner (Runtime property descriptor)
- items.components.tankmen_components.GROUP_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.tankmen_components.Rank - **INHERITS** -> items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.components.tankmen_components.Rank - **DECLARES_PROPERTY** -> items.components.tankmen_components.Rank.userString (Runtime property descriptor)
- items.components.tankmen_components.Rank - **DECLARES_PROPERTY** -> items.components.tankmen_components.Rank.icon (Runtime property descriptor)
- items.components.tankmen_components.Rank - **DECLARES_PROPERTY** -> items.components.tankmen_components.Rank.name (Runtime property descriptor)
- items.components.tankmen_components - **IMPORTS** -> typing (Runtime module namespace reference)
- items.components.tankmen_components - **IMPORTS** -> items.components.skills_constants (Runtime module namespace reference)
- items.components.tankmen_components - **IMPORTS** -> items.components.legacy_stuff (Runtime module namespace reference)
- items.components.tankmen_components.NationConfig - **INHERITS** -> items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.components.tankmen_components.NationConfig - **DECLARES_METHOD** -> items.components.tankmen_components.NationConfig.getExtensionLessIcon (Runtime class dictionary)
- items.components.tankmen_components.NationConfig - **DECLARES_METHOD** -> items.components.tankmen_components.NationConfig.getGroups (Runtime class dictionary)
- items.components.tankmen_components.NationConfig - **DECLARES_METHOD** -> items.components.tankmen_components.NationConfig.hasFirstName (Runtime class dictionary)
- items.components.tankmen_components.NationConfig - **DECLARES_METHOD** -> items.components.tankmen_components.NationConfig.getFirstName (Runtime class dictionary)
- items.components.tankmen_components.NationConfig - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationConfig.roleRanks (Runtime property descriptor)
- items.components.tankmen_components.NationConfig - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationConfig.lastNames (Runtime property descriptor)
- items.components.tankmen_components.NationConfig - **DECLARES_METHOD** -> items.components.tankmen_components.NationConfig.getIcon (Runtime class dictionary)
- items.components.tankmen_components.NationConfig - **DECLARES_METHOD** -> items.components.tankmen_components.NationConfig.hasLastName (Runtime class dictionary)
- items.components.tankmen_components.NationConfig - **DECLARES_METHOD** -> items.components.tankmen_components.NationConfig.hasIcon (Runtime class dictionary)
- items.components.tankmen_components.NationConfig - **DECLARES_METHOD** -> items.components.tankmen_components.NationConfig.getLastName (Runtime class dictionary)
- items.components.tankmen_components.NationConfig - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationConfig.icons (Runtime property descriptor)
- items.components.tankmen_components.NationConfig - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationConfig.ranks (Runtime property descriptor)
- items.components.tankmen_components.NationConfig - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationConfig.premiumGroups (Runtime property descriptor)
- items.components.tankmen_components.NationConfig - **DECLARES_METHOD** -> items.components.tankmen_components.NationConfig.getRank (Runtime class dictionary)
- items.components.tankmen_components.NationConfig - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationConfig.firstNames (Runtime property descriptor)
- items.components.tankmen_components.NationConfig - **DECLARES_METHOD** -> items.components.tankmen_components.NationConfig.getRoleRanks (Runtime class dictionary)
- items.components.tankmen_components.NationConfig - **DECLARES_PROPERTY** -> items.components.tankmen_components.NationConfig.normalGroups (Runtime property descriptor)
- items.components.tankmen_components.LoreComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.tankmen_components.LoreComponent - **DECLARES_METHOD** -> items.components.tankmen_components.LoreComponent.addDescrForGroup (Runtime class dictionary)
- items.components.tankmen_components.LoreComponent - **DECLARES_METHOD** -> items.components.tankmen_components.LoreComponent.getLoreDescrForGroup (Runtime class dictionary)
- items.components.tankmen_components.LoreComponent - **DECLARES_METHOD** -> items.components.tankmen_components.LoreComponent.addNationDescrForGroup (Runtime class dictionary)
- items.components.tankmen_components.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)