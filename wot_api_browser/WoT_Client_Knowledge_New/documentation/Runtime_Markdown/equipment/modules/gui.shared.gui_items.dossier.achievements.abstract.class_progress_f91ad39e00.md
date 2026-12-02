# gui.shared.gui_items.dossier.achievements.abstract.class_progress

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier.achievements.abstract.class_progress
- **Objects:** 20
- **Updated:** 2026-12-02 11:16:37

## Objects

### gui.shared.gui_items.dossier.achievements.abstract.class_progress

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ClassProgressAchievement", 
    "RECORD_CONFIGS", 
    "SimpleProgressAchievement", 
    "absolute_import", 
    "backport", 
    "division", 
    "i18n"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "MIN_LVL", 
    "NO_LVL", 
    "_currentProgressValue", 
    "_getUserNameCtx", 
    "_readCurrentProgressValue", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "getI18nValue", 
    "getIconName", 
    "getNotificationInfo", 
    "getProgressValue", 
    "getUserName", 
    "getValue", 
    "isInNear"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement._getUserNameCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement._readLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement._readLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement.getI18nValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement.getNotificationInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement.getProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement.isInNear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_progressValue", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "_readProgressValue", 
    "getProgressValue", 
    "hasProgress", 
    "isInNear"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement._readLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement._readLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement.getProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement.hasProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement.isInNear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement.hasProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.SimpleProgressAchievement.isInNear (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement.getValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement._getUserNameCtx (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement.isInNear (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement.getNotificationInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement.getI18nValue (Runtime class dictionary)