# gui.shared.gui_items.dossier.achievements.mark_on_gun

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier.achievements.mark_on_gun
- **Objects:** 67
- **Updated:** 2026-12-02 11:16:41

## Objects

### gui.shared.gui_items.dossier.achievements.mark_on_gun

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "MARK_ON_GUN", 
    "MarkOnGunAchievement", 
    "NATION_NAMES", 
    "RegularAchievement", 
    "_AB", 
    "absolute_import", 
    "backport", 
    "i18n", 
    "makeHtmlString", 
    "vehicles"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MARK_ON_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

marksOnGun

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "IT_95X85", 
    "_MarkOnGunAchievement__damageRating", 
    "_MarkOnGunAchievement__getIconPath", 
    "_MarkOnGunAchievement__nationId", 
    "_getActualName", 
    "_readDamageRating", 
    "_readVehicleNationID", 
    "getDamageRating", 
    "getI18nValue", 
    "getIcons", 
    "getUserCondition", 
    "getVehicleNationID", 
    "setDamageRating", 
    "setVehicleNationID"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement._MarkOnGunAchievement__getIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dir_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

**Additional Topics:** File System and Packages, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement._getActualName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement._readDamageRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

**Additional Topics:** Damage and Destruction, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement._readVehicleNationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getDamageRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

**Additional Topics:** Damage and Destruction, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getI18nValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getUserCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getVehicleNationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.setDamageRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

**Additional Topics:** Damage and Destruction, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.setVehicleNationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement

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

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.ICON_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._RegularAchievement__getPredefinedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._getActualName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._getDoneStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._readLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._readLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._readValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.canDisplayAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.checkIsInDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.checkIsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getHugeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getI18nValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getIcon32x32

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getNotificationInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getRecordName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getResourceName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getShowCondSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserHeroInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserWebDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.hasCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** Statistics and Analytics, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.hasProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.hasRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isApproachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isAvailableInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isInDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.tryGetBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.tryGetMediumIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.tryGetSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.mark_on_gun._AB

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

### gui.shared.gui_items.dossier.achievements.mark_on_gun.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getDamageRating (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.setVehicleNationID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement._MarkOnGunAchievement__getIconPath (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement._getActualName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.setDamageRating (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getUserCondition (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement._readVehicleNationID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement._readDamageRating (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getVehicleNationID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getIcons (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.mark_on_gun - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.mark_on_gun - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.hasCounter (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.canDisplayAchievement (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.tryGetSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserHeroInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._getActualName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._getDoneStatus (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getSection (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.tryGetMediumIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserCondition (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.hasProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._RegularAchievement__getPredefinedValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.checkIsInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.hasRibbon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isHidden (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getWeight (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isDone (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isAvailableInQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getIcon32x32 (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getResourceName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserWebDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isApproachable (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getRecordName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getType (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.ICON_TYPE (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getShowCondSeparator (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.tryGetBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getHugeIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getIcons (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getNotificationInfo (Runtime class dictionary)