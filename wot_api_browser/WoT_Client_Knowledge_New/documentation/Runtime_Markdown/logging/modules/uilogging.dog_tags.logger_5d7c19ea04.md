# uilogging.dog_tags.logger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/uilogging.dog_tags.logger
- **Objects:** 31
- **Updated:** 2026-12-02 11:23:13

## Objects

### uilogging.dog_tags.logger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/dog_tags/logger.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AnimatedDogTagsViewLogger", 
    "DogTagAchievementStates", 
    "DogTagActions", 
    "DogTagsMetricsLoger", 
    "DogTagsTooltipLogger", 
    "DogTagsViewKeys", 
    "DogTagsViewLogger", 
    "FEATURE", 
    "MIN_VIEW_TIME", 
    "MetricsLogger", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "getAchievementByID", 
    "noexcept"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.dog_tags.logger.AnimatedDogTagsViewLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_AnimatedDogTagsViewLogger__getStateInfo", 
    "_parentScreen", 
    "logClick", 
    "logClickAchievement", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.dog_tags.logger.DogTagsMetricsLoger"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.dog_tags.logger.AnimatedDogTagsViewLogger._AnimatedDogTagsViewLogger__getStateInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.dog_tags.logger.AnimatedDogTagsViewLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.dog_tags.logger.AnimatedDogTagsViewLogger.logClick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.dog_tags.logger.AnimatedDogTagsViewLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.dog_tags.logger.AnimatedDogTagsViewLogger.logClickAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.dog_tags.logger.AnimatedDogTagsViewLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### uilogging.dog_tags.logger.AnimatedDogTagsViewLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.dog_tags.logger.AnimatedDogTagsViewLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.dog_tags.logger.DogTagAchievementStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COMPLETED", 
    "IN_PROGRESS", 
    "NO_PROGRESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.dog_tags.logger.DogTagAchievementStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.dog_tags.logger.DogTagAchievementStates"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.dog_tags.logger.DogTagActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CLICK", 
    "DISPLAY", 
    "VIEWED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.dog_tags.logger.DogTagActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.dog_tags.logger.DogTagActions"
}

**Additional Topics:** Equipment and Consumables

### uilogging.dog_tags.logger.DogTagsMetricsLoger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "logClick", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.dog_tags.logger.DogTagsMetricsLoger.logClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.dog_tags.logger.DogTagsMetricsLoger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.dog_tags.logger.DogTagsMetricsLoger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.dog_tags.logger.DogTagsMetricsLoger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### uilogging.dog_tags.logger.DogTagsTooltipLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_currentViewKey", 
    "_parentViewKey", 
    "reset", 
    "viewClosed", 
    "viewOpened"
  ], 
  "bases": [
    "uilogging.dog_tags.logger.DogTagsMetricsLoger"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.dog_tags.logger.DogTagsTooltipLogger.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.dog_tags.logger.DogTagsTooltipLogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.dog_tags.logger.DogTagsTooltipLogger.viewClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.dog_tags.logger.DogTagsTooltipLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.dog_tags.logger.DogTagsTooltipLogger.viewOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.dog_tags.logger.DogTagsTooltipLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.dog_tags.logger.DogTagsViewKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACCOUNT_DASHBOARD", 
    "ANIMATED_DOG_TAG", 
    "DOG_TAG", 
    "HANGAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.dog_tags.logger.DogTagsViewKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.dog_tags.logger.DogTagsViewKeys"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.dog_tags.logger.DogTagsViewLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_parentScreen", 
    "logClick", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.dog_tags.logger.DogTagsMetricsLoger"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.dog_tags.logger.DogTagsViewLogger.logClick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.dog_tags.logger.DogTagsViewLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.dog_tags.logger.DogTagsViewLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.dog_tags.logger.DogTagsViewLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.dog_tags.logger.FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dog_tags

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### uilogging.dog_tags.logger.MIN_VIEW_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.dog_tags.logger.MetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.dog_tags.logger.MetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.dog_tags.logger.MetricsLogger"
}

### uilogging.dog_tags.logger.MetricsLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.dog_tags.logger.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.dog_tags.logger.MetricsLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.dog_tags.logger.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.dog_tags.logger.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### uilogging.dog_tags.logger.getAchievementByID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.dog_tags.logger.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- uilogging.dog_tags.logger.AnimatedDogTagsViewLogger - **INHERITS** -> uilogging.dog_tags.logger.DogTagsMetricsLoger (Runtime class __bases__)
- uilogging.dog_tags.logger.AnimatedDogTagsViewLogger - **DECLARES_METHOD** -> uilogging.dog_tags.logger.AnimatedDogTagsViewLogger.logClickAchievement (Runtime class dictionary)
- uilogging.dog_tags.logger.AnimatedDogTagsViewLogger - **DECLARES_METHOD** -> uilogging.dog_tags.logger.AnimatedDogTagsViewLogger.onViewOpen (Runtime class dictionary)
- uilogging.dog_tags.logger.AnimatedDogTagsViewLogger - **DECLARES_METHOD** -> uilogging.dog_tags.logger.AnimatedDogTagsViewLogger.logClick (Runtime class dictionary)
- uilogging.dog_tags.logger.AnimatedDogTagsViewLogger - **DECLARES_METHOD** -> uilogging.dog_tags.logger.AnimatedDogTagsViewLogger._AnimatedDogTagsViewLogger__getStateInfo (Runtime class dictionary)
- uilogging.dog_tags.logger.DogTagsTooltipLogger - **INHERITS** -> uilogging.dog_tags.logger.DogTagsMetricsLoger (Runtime class __bases__)
- uilogging.dog_tags.logger.DogTagsTooltipLogger - **DECLARES_METHOD** -> uilogging.dog_tags.logger.DogTagsTooltipLogger.reset (Runtime class dictionary)
- uilogging.dog_tags.logger.DogTagsTooltipLogger - **DECLARES_METHOD** -> uilogging.dog_tags.logger.DogTagsTooltipLogger.viewClosed (Runtime class dictionary)
- uilogging.dog_tags.logger.DogTagsTooltipLogger - **DECLARES_METHOD** -> uilogging.dog_tags.logger.DogTagsTooltipLogger.viewOpened (Runtime class dictionary)
- uilogging.dog_tags.logger.MetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.dog_tags.logger.MetricsLogger - **DECLARES_METHOD** -> uilogging.dog_tags.logger.MetricsLogger.log (Runtime class dictionary)
- uilogging.dog_tags.logger.MetricsLogger - **DECLARES_METHOD** -> uilogging.dog_tags.logger.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.dog_tags.logger.MetricsLogger - **DECLARES_METHOD** -> uilogging.dog_tags.logger.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.dog_tags.logger.DogTagActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.dog_tags.logger.DogTagActions - **DECLARES_METHOD** -> uilogging.dog_tags.logger.DogTagActions._member_type_ (Runtime class dictionary)
- uilogging.dog_tags.logger.DogTagsViewKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.dog_tags.logger.DogTagsViewKeys - **DECLARES_METHOD** -> uilogging.dog_tags.logger.DogTagsViewKeys._member_type_ (Runtime class dictionary)
- uilogging.dog_tags.logger.DogTagsViewLogger - **INHERITS** -> uilogging.dog_tags.logger.DogTagsMetricsLoger (Runtime class __bases__)
- uilogging.dog_tags.logger.DogTagsViewLogger - **DECLARES_METHOD** -> uilogging.dog_tags.logger.DogTagsViewLogger.logClick (Runtime class dictionary)
- uilogging.dog_tags.logger.DogTagsViewLogger - **DECLARES_METHOD** -> uilogging.dog_tags.logger.DogTagsViewLogger.onViewOpen (Runtime class dictionary)
- uilogging.dog_tags.logger.DogTagsMetricsLoger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.dog_tags.logger.DogTagsMetricsLoger - **DECLARES_METHOD** -> uilogging.dog_tags.logger.DogTagsMetricsLoger.logClick (Runtime class dictionary)
- uilogging.dog_tags.logger.DogTagsMetricsLoger - **DECLARES_METHOD** -> uilogging.dog_tags.logger.DogTagsMetricsLoger.onViewOpen (Runtime class dictionary)
- uilogging.dog_tags.logger.DogTagAchievementStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.dog_tags.logger.DogTagAchievementStates - **DECLARES_METHOD** -> uilogging.dog_tags.logger.DogTagAchievementStates._member_type_ (Runtime class dictionary)