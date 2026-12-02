# gui.shared.gui_items.dossier.achievements.abstract.regular

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier.achievements.abstract.regular
- **Objects:** 66
- **Updated:** 2026-12-02 11:16:39

## Objects

### gui.shared.gui_items.dossier.achievements.abstract.regular

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "GUIItem", 
    "R", 
    "RECORD_MAX_VALUES", 
    "RegularAchievement", 
    "absolute_import", 
    "achievements", 
    "backport", 
    "cmp", 
    "dyn_or_num", 
    "i18n"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem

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

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.innationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.intCDO

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.nationName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.nationUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.strCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Progression and Economy, Resources and Configuration

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "ICON_DEFAULT", 
    "ICON_PATH_180X180", 
    "ICON_PATH_32X32", 
    "ICON_PATH_67X71", 
    "ICON_PATH_95X85", 
    "ICON_TYPE", 
    "_RegularAchievement__getPredefinedValue", 
    "_block", 
    "_compare", 
    "_getActualName", 
    "_getDoneStatus", 
    "_isDone", 
    "_isInDossier", 
    "_isValid", 
    "_lvlUpTotalValue", 
    "_lvlUpValue", 
    "_name", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "_readValue", 
    "_value", 
    "canDisplayAchievement", 
    "checkIsInDossier", 
    "checkIsValid", 
    "getBigIcon", 
    "getBlock", 
    "getHugeIcon", 
    "getI18nValue", 
    "getIcon32x32", 
    "getIconName", 
    "getIcons", 
    "getLevelUpTotalValue", 
    "getLevelUpValue", 
    "getName", 
    "getNextLevelInfo", 
    "getNotificationInfo", 
    "getProgressValue", 
    "getRecordName", 
    "getResourceName", 
    "getSection", 
    "getShowCondSeparator", 
    "getSmallIcon", 
    "getType", 
    "getUserCondition", 
    "getUserDescription", 
    "getUserHeroInfo", 
    "getUserName", 
    "getUserWebDescription", 
    "getValue", 
    "getWeight", 
    "hasCounter", 
    "hasProgress", 
    "hasRibbon", 
    "isActive", 
    "isApproachable", 
    "isAvailableInQuest", 
    "isDone", 
    "isHidden", 
    "isInDossier", 
    "isValid", 
    "tryGetBigIcon", 
    "tryGetMediumIcon", 
    "tryGetSmallIcon"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.ICON_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._RegularAchievement__getPredefinedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._getActualName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._getDoneStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._readLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._readLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._readValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.canDisplayAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.checkIsInDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.checkIsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getHugeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getI18nValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getIcon32x32

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getNotificationInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getRecordName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getResourceName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getShowCondSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserHeroInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserWebDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.hasCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** Statistics and Analytics, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.hasProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.hasRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isApproachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isAvailableInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isInDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.tryGetBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.tryGetMediumIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.tryGetSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.regular.dyn_or_num

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.shared.gui_items.dossier.achievements.abstract.regular - **IMPORTS** -> dossiers2.ui.achievements (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.nationName (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.strCD (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.intCD (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.intCDO (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.nationID (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.innationID (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract.regular - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.hasCounter (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.canDisplayAchievement (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.tryGetSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserHeroInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._getActualName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._getDoneStatus (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getSection (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.tryGetMediumIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserCondition (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.hasProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._RegularAchievement__getPredefinedValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.checkIsInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.hasRibbon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isHidden (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getWeight (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isDone (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isAvailableInQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getIcon32x32 (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getResourceName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserWebDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isApproachable (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getRecordName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getType (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.ICON_TYPE (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getShowCondSeparator (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.tryGetBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getHugeIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getIcons (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getNotificationInfo (Runtime class dictionary)