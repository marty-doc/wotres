# gui.shared.gui_items.dossier.achievements.class_progress_achvs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier.achievements.class_progress_achvs
- **Objects:** 110
- **Updated:** 2026-12-02 11:16:40

## Objects

### gui.shared.gui_items.dossier.achievements.class_progress_achvs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/achievements/class_progress_achvs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BattleTestedAchievement", 
    "ClassProgressAchievement", 
    "Deprecated", 
    "ForTacticalOperationsAchievement", 
    "Fortification", 
    "GuardsmanAchievement", 
    "MakerOfHistoryAchievement", 
    "MarkI100Years", 
    "MedalAbramsAchievement", 
    "MedalCariusAchievement", 
    "MedalEkinsAchievement", 
    "MedalKayAchievement", 
    "MedalKnispelAchievement", 
    "MedalLavrinenkoAchievement", 
    "MedalLeClercAchievement", 
    "MedalPoppelAchievement", 
    "MedalRotmistrovAchievement", 
    "NoProgressBar", 
    "RankedDivisionFighterAchievement", 
    "RankedStayingPowerAchievement", 
    "ReferralProgramClassAchievement", 
    "SoldierOfFortuneAchievement", 
    "StormLordAchievement", 
    "StrategicOperationsAchievement", 
    "WinnerLaurelsAchievement", 
    "_AB", 
    "absolute_import", 
    "validators"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement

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

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement._getUserNameCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement._readLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement._readLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getI18nValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getNotificationInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.isInNear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.Deprecated

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.Deprecated.checkIsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.Deprecated"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.Fortification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.Fortification.checkIsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.Fortification"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar", 
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar", 
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MarkI100Years

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MarkI100Years.checkIsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MarkI100Years"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_readLevelUpTotalValue", 
    "_readLevelUpValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar._readLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar._readLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_RankedDivisionFighterAchievement__ACHIEVEMENT_COUNTER", 
    "_RankedDivisionFighterAchievement__ACHIEVEMENT_NAME", 
    "_RankedDivisionFighterAchievement__DEFAULT_LEVEL", 
    "_RankedDivisionFighterAchievement__getLvlValue", 
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "_readValue", 
    "checkIsInDossier", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement._RankedDivisionFighterAchievement__getLvlValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement._readValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement.checkIsInDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_RankedStayingPowerAchievement__ACHIEVEMENT_COUNTER", 
    "_RankedStayingPowerAchievement__ACHIEVEMENT_NAME", 
    "_RankedStayingPowerAchievement__DEFAULT_LEVEL", 
    "_RankedStayingPowerAchievement__getLvlValue", 
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "_readValue", 
    "checkIsInDossier", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement._RankedStayingPowerAchievement__getLvlValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement._readValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement.checkIsInDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "checkIsValid", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement.checkIsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.Fortification", 
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar", 
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar", 
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar", 
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement._readCurrentProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.class_progress_achvs._AB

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

- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ReferralProgramClassAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKayAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.BattleTestedAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.Fortification - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.Fortification - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.Fortification.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.Deprecated - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.Deprecated - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.Deprecated.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.NoProgressBar._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs - **IMPORTS** -> gui.shared.gui_items.dossier.achievements.validators (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalPoppelAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLeClercAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalEkinsAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalLavrinenkoAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalRotmistrovAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalKnispelAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.StormLordAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.StrategicOperationsAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.Fortification (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.SoldierOfFortuneAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalCariusAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.WinnerLaurelsAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.GuardsmanAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MedalAbramsAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement.checkIsInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement._RankedStayingPowerAchievement__getLvlValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedStayingPowerAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MarkI100Years - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MarkI100Years - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MarkI100Years.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement.checkIsInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.RankedDivisionFighterAchievement._RankedDivisionFighterAchievement__getLvlValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement._getUserNameCtx (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.isInNear (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getNotificationInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ClassProgressAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.MakerOfHistoryAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.class_progress_achvs.ForTacticalOperationsAchievement._readCurrentProgressValue (Runtime class dictionary)