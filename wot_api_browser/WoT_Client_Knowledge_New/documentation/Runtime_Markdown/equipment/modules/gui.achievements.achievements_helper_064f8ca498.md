# gui.achievements.achievements_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.achievements.achievements_helper
- **Objects:** 38
- **Updated:** 2026-12-02 11:03:48

## Objects

### gui.achievements.achievements_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/achievements/achievements_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ACHIEVEMENT_TYPE", 
    "AchievementModel", 
    "AchievementSectionModel", 
    "AchievementType", 
    "COUNTER_TYPE_MAP", 
    "CounterType", 
    "DB_ID_TO_RECORD", 
    "RECORD_DB_IDS", 
    "_ACHIEVEMENT_TYPE_MAP", 
    "convertAchievementsToDbIds", 
    "convertDbIdsToAchievements", 
    "fillAchievementModel", 
    "fillAchievementSectionModel", 
    "isRareAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.achievements.achievements_helper.ACHIEVEMENT_TYPE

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

### gui.achievements.achievements_helper.AchievementModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getBlock", 
    "getCounterType", 
    "getIsNew", 
    "getName", 
    "getRareBigIconId", 
    "getRareIconId", 
    "getResourceName", 
    "getType", 
    "getValue", 
    "setBlock", 
    "setCounterType", 
    "setIsNew", 
    "setName", 
    "setRareBigIconId", 
    "setRareIconId", 
    "setResourceName", 
    "setType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementModel.getBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementModel.getCounterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementModel.getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementModel.getRareBigIconId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementModel.getRareIconId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementModel.getResourceName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Resources and Configuration

### gui.achievements.achievements_helper.AchievementModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementModel.setBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementModel.setCounterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementModel.setIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementModel.setRareBigIconId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementModel.setRareIconId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementModel.setResourceName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Resources and Configuration

### gui.achievements.achievements_helper.AchievementModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementSectionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getAchievements", 
    "getAchievementsType", 
    "getType", 
    "setAchievements", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Resources and Configuration

### gui.achievements.achievements_helper.AchievementSectionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementSectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Resources and Configuration

### gui.achievements.achievements_helper.AchievementSectionModel.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementSectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Resources and Configuration

### gui.achievements.achievements_helper.AchievementSectionModel.getAchievementsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementSectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Resources and Configuration

### gui.achievements.achievements_helper.AchievementSectionModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementSectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Resources and Configuration

### gui.achievements.achievements_helper.AchievementSectionModel.setAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementSectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Resources and Configuration

### gui.achievements.achievements_helper.AchievementSectionModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementSectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Resources and Configuration

### gui.achievements.achievements_helper.AchievementType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CLASS", 
    "CUSTOM", 
    "RARE", 
    "REPEATABLE", 
    "SERIES", 
    "SINGLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.achievements.achievements_helper.AchievementType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.AchievementType"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.achievements.achievements_helper.CounterType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "NONE", 
    "SERIES", 
    "SIMPLE", 
    "STAGES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Statistics and Analytics, User Interface, Progression and Economy

### gui.achievements.achievements_helper.CounterType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_helper.CounterType"
}

**Additional Topics:** Statistics and Analytics, User Interface, Progression and Economy

### gui.achievements.achievements_helper.convertAchievementsToDbIds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achivements)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.achievements.achievements_helper.convertDbIdsToAchievements

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.achievements.achievements_helper.fillAchievementModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievement)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.achievements.achievements_helper.fillAchievementSectionModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Resources and Configuration

### gui.achievements.achievements_helper.isRareAchievement

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievement)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.achievements.achievements_helper.AchievementType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.achievements.achievements_helper.AchievementType - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementType._member_type_ (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.setRareIconId (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.setValue (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.setName (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.setCounterType (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.getType (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel._initialize (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.getResourceName (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.setBlock (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.getRareBigIconId (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.getName (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.getIsNew (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.getBlock (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.getCounterType (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.setIsNew (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.getValue (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.setRareBigIconId (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.setResourceName (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.setType (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementModel.getRareIconId (Runtime class dictionary)
- gui.achievements.achievements_helper.CounterType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.achievements.achievements_helper.CounterType - **DECLARES_METHOD** -> gui.achievements.achievements_helper.CounterType._member_type_ (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementSectionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.achievements.achievements_helper.AchievementSectionModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementSectionModel.setAchievements (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementSectionModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementSectionModel._initialize (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementSectionModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementSectionModel.getType (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementSectionModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementSectionModel.getAchievementsType (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementSectionModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementSectionModel.getAchievements (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementSectionModel - **DECLARES_METHOD** -> gui.achievements.achievements_helper.AchievementSectionModel.setType (Runtime class dictionary)