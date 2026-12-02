# gui.shared.gui_items.dossier.achievements.abstract.stage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier.achievements.abstract.stage
- **Objects:** 57
- **Updated:** 2026-12-02 11:16:40

## Objects

### gui.shared.gui_items.dossier.achievements.abstract.stage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/achievements/abstract/stage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACHIEVEMENT_TYPE", 
    "RegularAchievement", 
    "StageAchievement", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.ACHIEVEMENT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLASS", 
    "CUSTOM", 
    "REPEATABLE", 
    "SERIES", 
    "SINGLE"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement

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

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.ICON_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement._RegularAchievement__getPredefinedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement._getActualName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement._getDoneStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement._readLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement._readLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement._readValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.canDisplayAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.checkIsInDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.checkIsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getHugeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getI18nValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getIcon32x32

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getNotificationInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getRecordName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getResourceName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getShowCondSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getUserCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getUserDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getUserHeroInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getUserWebDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.hasCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** Statistics and Analytics, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.hasProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.hasRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.isApproachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.isAvailableInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.isDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.isInDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.tryGetBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.tryGetMediumIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.tryGetSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.StageAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getActualName", 
    "checkIsValid", 
    "getType"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.StageAchievement._getActualName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.StageAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.StageAchievement.checkIsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.StageAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.stage.StageAchievement.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.stage.StageAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.shared.gui_items.dossier.achievements.abstract.stage.StageAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.stage.StageAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.StageAchievement.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.StageAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.StageAchievement.getType (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.StageAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.StageAchievement._getActualName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.hasCounter (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.canDisplayAchievement (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.tryGetSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getUserHeroInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement._getActualName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement._getDoneStatus (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getSection (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.tryGetMediumIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getUserCondition (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.hasProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement._RegularAchievement__getPredefinedValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.checkIsInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.hasRibbon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.isHidden (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getWeight (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.isDone (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.isInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.isAvailableInQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getIcon32x32 (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.isValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getResourceName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getUserWebDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.isApproachable (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getRecordName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.isActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getType (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.ICON_TYPE (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getShowCondSeparator (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.tryGetBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getHugeIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getIcons (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.stage.RegularAchievement.getNotificationInfo (Runtime class dictionary)