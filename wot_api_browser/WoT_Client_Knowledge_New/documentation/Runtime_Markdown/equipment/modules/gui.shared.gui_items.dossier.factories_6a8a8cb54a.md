# gui.shared.gui_items.dossier.factories

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier.factories
- **Objects:** 36
- **Updated:** 2026-12-02 11:16:43

## Objects

### gui.shared.gui_items.dossier.factories

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/factories.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ACHIEVEMENT_TYPE", 
    "HONORED_RANK_RECORD", 
    "LoyalServiceAchievement", 
    "RARE_STORAGE_RECORD", 
    "_", 
    "_AB", 
    "_ACHIEVEMENTS_BY_BLOCK", 
    "_ACHIEVEMENTS_BY_NAME", 
    "_ACHIEVEMENTS_BY_TYPE", 
    "_AchieveFactory", 
    "_BlockAchieveFactory", 
    "_CustomAchieveFactory", 
    "_NationAchieveFactory", 
    "_RareAchievesFactory", 
    "_SequenceAchieveFactory", 
    "_abstract_achievements", 
    "_as", 
    "_nID", 
    "absolute_import", 
    "getAchieveType", 
    "getAchievementFactory", 
    "nations", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories.ACHIEVEMENT_TYPE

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

### gui.shared.gui_items.dossier.factories.LoyalServiceAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getUserDescription"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.DeprecatedAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.factories.LoyalServiceAchievement.getUserDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories.LoyalServiceAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.factories._

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

italy

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._AB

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

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._AchieveFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "create", 
    "get", 
    "getAchieveClass", 
    "getBlock", 
    "getDossier", 
    "getName", 
    "isInDossier", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._AchieveFactory.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._AchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._AchieveFactory.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, achieveClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._AchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._AchieveFactory.getAchieveClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._AchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._AchieveFactory.getBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._AchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._AchieveFactory.getDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._AchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._AchieveFactory.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._AchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._AchieveFactory.isInDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._AchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._AchieveFactory.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._AchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._BlockAchieveFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "create", 
    "get"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.factories._AchieveFactory"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._BlockAchieveFactory.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._BlockAchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._BlockAchieveFactory.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, achieveClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._BlockAchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._CustomAchieveFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "create", 
    "get"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.factories._AchieveFactory"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._CustomAchieveFactory.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._CustomAchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._CustomAchieveFactory.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, achieveClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._CustomAchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._NationAchieveFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "create", 
    "get", 
    "getNationID"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.factories._AchieveFactory"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._NationAchieveFactory.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._NationAchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._NationAchieveFactory.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._NationAchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._NationAchieveFactory.getNationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._NationAchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._RareAchievesFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "get", 
    "isValid"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.factories._SequenceAchieveFactory"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._RareAchievesFactory.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._RareAchievesFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._RareAchievesFactory.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._RareAchievesFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._SequenceAchieveFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "create", 
    "get", 
    "isInDossier"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.factories._AchieveFactory"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._SequenceAchieveFactory.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._SequenceAchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._SequenceAchieveFactory.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, achieveClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._SequenceAchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._SequenceAchieveFactory.isInDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.factories._SequenceAchieveFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories._nID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories.getAchieveType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (record)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.factories.getAchievementFactory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.factories.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.gui_items.dossier.factories - **IMPORTS** -> gui.shared.gui_items.dossier.achievements (Runtime module namespace reference)
- gui.shared.gui_items.dossier.factories.LoyalServiceAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.DeprecatedAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.factories.LoyalServiceAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories.LoyalServiceAchievement.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._AchieveFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.factories._AchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._AchieveFactory.isInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._AchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._AchieveFactory.get (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._AchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._AchieveFactory.isValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._AchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._AchieveFactory.getName (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._AchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._AchieveFactory.getDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._AchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._AchieveFactory.getAchieveClass (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._AchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._AchieveFactory.create (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._AchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._AchieveFactory.getBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._BlockAchieveFactory - **INHERITS** -> gui.shared.gui_items.dossier.factories._AchieveFactory (Runtime class __bases__)
- gui.shared.gui_items.dossier.factories._BlockAchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._BlockAchieveFactory.create (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._BlockAchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._BlockAchieveFactory.get (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._RareAchievesFactory - **INHERITS** -> gui.shared.gui_items.dossier.factories._SequenceAchieveFactory (Runtime class __bases__)
- gui.shared.gui_items.dossier.factories._RareAchievesFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._RareAchievesFactory.isValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._RareAchievesFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._RareAchievesFactory.get (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._CustomAchieveFactory - **INHERITS** -> gui.shared.gui_items.dossier.factories._AchieveFactory (Runtime class __bases__)
- gui.shared.gui_items.dossier.factories._CustomAchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._CustomAchieveFactory.create (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._CustomAchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._CustomAchieveFactory.get (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories - **IMPORTS** -> gui.shared.gui_items.dossier.achievements.abstract (Runtime module namespace reference)
- gui.shared.gui_items.dossier.factories - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.shared.gui_items.dossier.factories._NationAchieveFactory - **INHERITS** -> gui.shared.gui_items.dossier.factories._AchieveFactory (Runtime class __bases__)
- gui.shared.gui_items.dossier.factories._NationAchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._NationAchieveFactory.getNationID (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._NationAchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._NationAchieveFactory.get (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._NationAchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._NationAchieveFactory.create (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._SequenceAchieveFactory - **INHERITS** -> gui.shared.gui_items.dossier.factories._AchieveFactory (Runtime class __bases__)
- gui.shared.gui_items.dossier.factories._SequenceAchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._SequenceAchieveFactory.isInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._SequenceAchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._SequenceAchieveFactory.get (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._SequenceAchieveFactory - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.factories._SequenceAchieveFactory.create (Runtime class dictionary)