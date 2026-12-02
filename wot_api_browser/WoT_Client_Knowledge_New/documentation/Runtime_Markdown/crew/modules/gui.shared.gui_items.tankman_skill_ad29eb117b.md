# gui.shared.gui_items.tankman_skill

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.shared.gui_items.tankman_skill
- **Objects:** 101
- **Updated:** 2026-12-02 11:16:55

## Objects

### gui.shared.gui_items.tankman_skill

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/tankman_skill.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BROTHERHOOD_SKILL_NAME", 
    "COMMANDER_BONUS", 
    "CONST_CONTAINER", 
    "CustomSkills", 
    "EMPTY_STRING", 
    "GUIItem", 
    "ISkill", 
    "ISkillData", 
    "ISkillPresenter", 
    "MAX_SKILL_LEVEL", 
    "R", 
    "ROLES_BY_SKILLS", 
    "SKILLS_BY_ROLES", 
    "SkillLearnState", 
    "SkillTypeName", 
    "TankmanSkill", 
    "_Skill", 
    "_SkillData", 
    "_SkillPresenter", 
    "absolute_import", 
    "backport", 
    "getIsRelevantForRole", 
    "getIsSkillEnable", 
    "getSkilLevel", 
    "getSkillLearnedState", 
    "getSkillRoleType", 
    "getSkillStates", 
    "getTankmanSkill", 
    "skill_presenter_helper", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.BROTHERHOOD_SKILL_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

brotherhood

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.COMMANDER_BONUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

commander_bonus

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.CONST_CONTAINER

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.tankman_skill.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.tankman_skill.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.tankman_skill.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.tankman_skill.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.tankman_skill.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.tankman_skill.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.CustomSkills

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CUSTOM_CREW_MAP", 
    "OFFSPRING_BROTHERHOOD", 
    "SABATON_BROTHERHOOD", 
    "WITCHES_BROTHERHOOD", 
    "YHA_BROTHERHOOD", 
    "_getCustomSkill", 
    "getCustomSkill"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.CustomSkills._getCustomSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (skillName, customCrewName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.tankman_skill.CustomSkills"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.CustomSkills.getCustomSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.tankman_skill.CustomSkills"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.EMPTY_STRING

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.GUIItem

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.GUIItem._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.GUIItem.innationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.GUIItem.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.GUIItem.intCDO

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.GUIItem.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.GUIItem.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.GUIItem.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.GUIItem.nationName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.GUIItem.nationUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.GUIItem.strCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "crewCustomName", 
    "customName", 
    "name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkill.crewCustomName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkill"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkill.customName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkill"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkill.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkill"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "isEnable", 
    "isLearned", 
    "isLearnedAsBonus", 
    "isLearnedAsMajor", 
    "isMaxLevel", 
    "isRelevant", 
    "isSituational", 
    "isSkillActive", 
    "isZero", 
    "learnState", 
    "level", 
    "roleType", 
    "setIsSkillActive", 
    "skillRole", 
    "tankmanRole", 
    "typeName"
  ], 
  "bases": [
    "skeletons.gui.skill.ISkill"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillData.isEnable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillData.isLearned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillData.isLearnedAsBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillData.isLearnedAsMajor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillData.isMaxLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillData.isRelevant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillData.isSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillData.isSkillActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillData.isZero

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillData.learnState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillData.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillData.roleType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillData.setIsSkillActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSkillActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillData.skillRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillData.tankmanRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillData.typeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "altDescription", 
    "altInfo", 
    "bigIconPath", 
    "currentLvlDescription", 
    "description", 
    "extensionLessIconName", 
    "icon", 
    "maxLvlDescription", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "skeletons.gui.skill.ISkill"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillPresenter.altDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillPresenter.altInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillPresenter.bigIconPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillPresenter.currentLvlDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillPresenter.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillPresenter.extensionLessIconName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillPresenter.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillPresenter.maxLvlDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillPresenter.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.ISkillPresenter.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.MAX_SKILL_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.R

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

### gui.shared.gui_items.tankman_skill.SkillLearnState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BONUS", 
    "MAJOR", 
    "UNLEARNED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.SkillTypeName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "COMMANDER_SPECIAL", 
    "COMMON", 
    "MAIN", 
    "SITUATIONAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.TankmanSkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.tankman_skill._SkillData", 
    "gui.shared.gui_items.tankman_skill._SkillPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._Skill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_crewCustomName", 
    "_customName", 
    "_name", 
    "crewCustomName", 
    "customName", 
    "name"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem", 
    "skeletons.gui.skill.ISkill"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._Skill.crewCustomName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._Skill"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._Skill.customName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._Skill"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._Skill.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._Skill"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_isEnable", 
    "_isRelevant", 
    "_isSkillActive", 
    "_isZero", 
    "_learnState", 
    "_level", 
    "_roleType", 
    "_skillRole", 
    "_tankmanRole", 
    "_typeName", 
    "isEnable", 
    "isLearned", 
    "isLearnedAsBonus", 
    "isLearnedAsMajor", 
    "isMaxLevel", 
    "isRelevant", 
    "isSituational", 
    "isSkillActive", 
    "isZero", 
    "learnState", 
    "level", 
    "roleType", 
    "setIsSkillActive", 
    "skillRole", 
    "tankmanRole", 
    "typeName"
  ], 
  "bases": [
    "gui.shared.gui_items.tankman_skill._Skill", 
    "skeletons.gui.skill.ISkillData"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillData.isEnable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillData.isLearned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillData.isLearnedAsBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillData.isLearnedAsMajor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillData.isMaxLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillData.isRelevant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillData.isSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillData.isSkillActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillData.isZero

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillData.learnState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillData.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillData.roleType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillData.setIsSkillActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSkillActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillData.skillRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillData.tankmanRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillData.typeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "altDescription", 
    "altInfo", 
    "bigIconPath", 
    "currentLvlDescription", 
    "description", 
    "extensionLessIconName", 
    "icon", 
    "maxLvlDescription", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.shared.gui_items.tankman_skill._Skill", 
    "skeletons.gui.skill.ISkillPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillPresenter.altDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillPresenter.altInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillPresenter.bigIconPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillPresenter.currentLvlDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillPresenter.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillPresenter.extensionLessIconName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillPresenter.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillPresenter.maxLvlDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillPresenter.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill._SkillPresenter.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.getIsRelevantForRole

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName, role)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.getIsSkillEnable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName, roles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.getSkilLevel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.getSkillLearnedState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName, skillRole, tankmanRole, skills, bonusSkills)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.getSkillRoleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.getSkillStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName, skillRole, tankman, tdescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.tankman_skill.getTankmanSkill

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.shared.gui_items.tankman_skill.GUIItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.GUIItem.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.GUIItem.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.GUIItem.nationName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.GUIItem.strCD (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.GUIItem.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.GUIItem.intCD (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.GUIItem - **DECLARES_METHOD** -> gui.shared.gui_items.tankman_skill.GUIItem._compare (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.GUIItem.intCDO (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.GUIItem.nationID (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.GUIItem.innationID (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill - **IMPORTS** -> gui.shared.utils.skill_presenter_helper (Runtime module namespace reference)
- gui.shared.gui_items.tankman_skill - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.tankman_skill._SkillPresenter - **INHERITS** -> gui.shared.gui_items.tankman_skill._Skill (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill._SkillPresenter - **INHERITS** -> skeletons.gui.skill.ISkillPresenter (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill._SkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillPresenter.userName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillPresenter.extensionLessIconName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillPresenter.description (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillPresenter.maxLvlDescription (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillPresenter.altInfo (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillPresenter.bigIconPath (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillPresenter.currentLvlDescription (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillPresenter.altDescription (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillPresenter.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillPresenter.icon (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.tankman_skill.ISkillData - **INHERITS** -> skeletons.gui.skill.ISkill (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.ISkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillData.isLearnedAsMajor (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillData.typeName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillData.skillRole (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillData.isMaxLevel (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillData.isSkillActive (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillData.isLearned (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData - **DECLARES_METHOD** -> gui.shared.gui_items.tankman_skill.ISkillData.setIsSkillActive (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.ISkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillData.roleType (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillData.learnState (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillData.isEnable (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillData.level (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillData.isSituational (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillData.isZero (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillData.isRelevant (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillData.isLearnedAsBonus (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillData.tankmanRole (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.CustomSkills - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.CustomSkills - **DECLARES_METHOD** -> gui.shared.gui_items.tankman_skill.CustomSkills._getCustomSkill (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.CustomSkills - **DECLARES_METHOD** -> gui.shared.gui_items.tankman_skill.CustomSkills.getCustomSkill (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill._Skill - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill._Skill - **INHERITS** -> skeletons.gui.skill.ISkill (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill._Skill - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._Skill.crewCustomName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._Skill - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._Skill.customName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._Skill - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._Skill.name (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkill - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.ISkill - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkill.name (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkill - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkill.customName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkill - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkill.crewCustomName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter - **INHERITS** -> skeletons.gui.skill.ISkill (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.ISkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillPresenter.userName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillPresenter.extensionLessIconName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillPresenter.description (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillPresenter.maxLvlDescription (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillPresenter.currentLvlDescription (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillPresenter.bigIconPath (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillPresenter.altInfo (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillPresenter.altDescription (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillPresenter.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill.ISkillPresenter.icon (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.SkillLearnState - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.tankman_skill.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.tankman_skill.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.tankman_skill.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.tankman_skill.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.tankman_skill.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.tankman_skill.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill._SkillData - **INHERITS** -> gui.shared.gui_items.tankman_skill._Skill (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill._SkillData - **INHERITS** -> skeletons.gui.skill.ISkillData (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill._SkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillData.isLearnedAsMajor (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillData.typeName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillData.skillRole (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillData.isMaxLevel (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillData.isSkillActive (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillData.isLearned (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData - **DECLARES_METHOD** -> gui.shared.gui_items.tankman_skill._SkillData.setIsSkillActive (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill._SkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillData.roleType (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillData.learnState (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillData.isEnable (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillData.level (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillData.isSituational (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillData.isZero (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillData.isRelevant (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillData.isLearnedAsBonus (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData - **DECLARES_PROPERTY** -> gui.shared.gui_items.tankman_skill._SkillData.tankmanRole (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.TankmanSkill - **INHERITS** -> gui.shared.gui_items.tankman_skill._SkillData (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.TankmanSkill - **INHERITS** -> gui.shared.gui_items.tankman_skill._SkillPresenter (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.SkillTypeName - **INHERITS** -> __builtin__.object (Runtime class __bases__)