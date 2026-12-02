# gui.shared.gui_items.dossier.achievements.abstract.rare

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier.achievements.abstract.rare
- **Objects:** 83
- **Updated:** 2026-12-02 11:16:39

## Objects

### gui.shared.gui_items.dossier.achievements.abstract.rare

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/achievements/abstract/rare.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "IMAGE_TYPE", 
    "IRaresCache", 
    "RareAchievement", 
    "RegularAchievement", 
    "_AB", 
    "absolute_import", 
    "dependency", 
    "imghdr", 
    "uuid", 
    "validators"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.IMAGE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "IT_180X180", 
    "IT_67X71"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "getAchievementImageUrl", 
    "getConditions", 
    "getDescription", 
    "getHeroInfo", 
    "getImageData", 
    "getTitle", 
    "isLocallyLoaded", 
    "onImageReceived", 
    "onTextReceived", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getAchievementImageUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgType, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getHeroInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getImageData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgType, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.isLocallyLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listOfIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "SHOW_COUNTER", 
    "_rareID", 
    "_readValue", 
    "_requestImageID", 
    "canDisplayAchievement", 
    "checkIsInDossier", 
    "checkIsValid", 
    "getIconName", 
    "getIcons", 
    "getRareID", 
    "getRecordName", 
    "getUserCondition", 
    "getUserDescription", 
    "getUserHeroInfo", 
    "getUserName", 
    "hasCounter", 
    "isAvailableInQuest", 
    "rareAchievesCache", 
    "requestBigImageID", 
    "requestBigImagePath", 
    "requestImageID", 
    "requestImagePath"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement._readValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement._requestImageID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.canDisplayAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.checkIsInDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, rareID, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.checkIsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getRareID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getRecordName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getUserCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getUserDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getUserHeroInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.hasCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** Statistics and Analytics, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.isAvailableInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.requestBigImageID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.requestBigImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** Client-Server Communication, File System and Packages, User Interface, Missions and Objectives

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.requestImageID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.requestImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

**Additional Topics:** Client-Server Communication, File System and Packages, User Interface, Missions and Objectives

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement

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

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.ICON_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._RegularAchievement__getPredefinedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._getActualName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._getDoneStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._readLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._readLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._readValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.canDisplayAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.checkIsInDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.checkIsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getHugeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getI18nValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getIcon32x32

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getNotificationInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getRecordName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getResourceName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getShowCondSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserHeroInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserWebDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.hasCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** Statistics and Analytics, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.hasProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.hasRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isApproachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isAvailableInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isInDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.tryGetBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.tryGetMediumIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.tryGetSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.rare._AB

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.shared.gui_items.dossier.achievements.abstract.rare - **IMPORTS** -> uuid (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract.rare - **IMPORTS** -> imghdr (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IMAGE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.rare - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract.rare - **IMPORTS** -> gui.shared.gui_items.dossier.achievements.validators (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.isAvailableInQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.canDisplayAchievement (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.requestImageID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement._requestImageID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getUserHeroInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getRecordName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.checkIsInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getUserCondition (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getRareID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.requestBigImagePath (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getIcons (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.requestBigImageID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.hasCounter (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.requestImagePath (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.hasCounter (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.canDisplayAchievement (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.tryGetSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserHeroInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._getActualName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._getDoneStatus (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getSection (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.tryGetMediumIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserCondition (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.hasProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._RegularAchievement__getPredefinedValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.checkIsInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.hasRibbon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isHidden (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getWeight (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isDone (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isAvailableInQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getIcon32x32 (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getResourceName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserWebDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isApproachable (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getRecordName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getType (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.ICON_TYPE (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getShowCondSeparator (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.tryGetBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getHugeIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getIcons (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getNotificationInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.request (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getAchievementImageUrl (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getImageData (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.isLocallyLoaded (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getConditions (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getHeroInfo (Runtime class dictionary)