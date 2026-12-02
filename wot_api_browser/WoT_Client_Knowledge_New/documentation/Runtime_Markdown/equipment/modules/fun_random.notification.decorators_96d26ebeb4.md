# fun_random.notification.decorators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.notification.decorators
- **Objects:** 41
- **Updated:** 2026-12-02 10:59:56

## Objects

### fun_random.notification.decorators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/notification/decorators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FunProgressionWatcher", 
    "FunRandomNewSubModesMessageDecorator", 
    "FunRandomProgressionStageMessageDecorator", 
    "FunSubModesState", 
    "FunSubModesWatcher", 
    "MessageDecorator", 
    "_BUTTON_STATE", 
    "absolute_import"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunProgressionWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunProgressionWatcher.getActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunProgressionWatcher"
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunProgressionWatcher.showActiveProgressionPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunProgressionWatcher"
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunProgressionWatcher.startProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunProgressionWatcher"
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunProgressionWatcher.stopProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunProgressionWatcher"
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_FunRandomNewSubModesMessageDecorator__updateButtons", 
    "_FunRandomNewSubModesMessageDecorator__updateSubModes", 
    "_HIDDEN_STATES", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator._FunRandomNewSubModesMessageDecorator__updateButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator._FunRandomNewSubModesMessageDecorator__updateSubModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_FunRandomProgressionStageMessageDecorator__updateButtons", 
    "_FunRandomProgressionStageMessageDecorator__updateProgression", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator._FunRandomProgressionStageMessageDecorator__updateButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator"
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator._FunRandomProgressionStageMessageDecorator__updateProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator"
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator"
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator"
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunSubModesState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AFTER_SEASON", 
    "AVAILABLE", 
    "BEFORE_SEASON", 
    "BEFORE_STATES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "HIDDEN_ENTRY_STATES", 
    "HIDDEN_SELECTOR_STATES", 
    "INNER_STATES", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "SINGLE_FROZEN", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Resources and Configuration, Social Features and Communication

### fun_random.notification.decorators.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Resources and Configuration, Social Features and Communication

### fun_random.notification.decorators.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.MessageDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_make", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.MessageDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.MessageDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.MessageDecorator.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.MessageDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.MessageDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators.MessageDecorator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### fun_random.notification.decorators._BUTTON_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "ENABLED", 
    "HIDDEN", 
    "VISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

## Relationships

- fun_random.notification.decorators._BUTTON_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.notification.decorators.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.notification.decorators.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.notification.decorators.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.notification.decorators.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.notification.decorators.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.notification.decorators.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.notification.decorators.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.notification.decorators.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.notification.decorators.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.notification.decorators.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.notification.decorators.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.notification.decorators.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.notification.decorators.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.notification.decorators.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.notification.decorators.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.notification.decorators.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.notification.decorators.FunProgressionWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.notification.decorators.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.notification.decorators.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.notification.decorators.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.notification.decorators.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.notification.decorators.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator - **DECLARES_METHOD** -> fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator._FunRandomProgressionStageMessageDecorator__updateButtons (Runtime class dictionary)
- fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator - **DECLARES_METHOD** -> fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator._make (Runtime class dictionary)
- fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator - **DECLARES_METHOD** -> fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator._FunRandomProgressionStageMessageDecorator__updateProgression (Runtime class dictionary)
- fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator - **DECLARES_METHOD** -> fun_random.notification.decorators.FunRandomProgressionStageMessageDecorator.clear (Runtime class dictionary)
- fun_random.notification.decorators.MessageDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- fun_random.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> fun_random.notification.decorators.MessageDecorator._make (Runtime class dictionary)
- fun_random.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> fun_random.notification.decorators.MessageDecorator.getSavedData (Runtime class dictionary)
- fun_random.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> fun_random.notification.decorators.MessageDecorator.getType (Runtime class dictionary)
- fun_random.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> fun_random.notification.decorators.MessageDecorator.update (Runtime class dictionary)
- fun_random.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> fun_random.notification.decorators.MessageDecorator.getOrder (Runtime class dictionary)
- fun_random.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> fun_random.notification.decorators.MessageDecorator.getGroup (Runtime class dictionary)
- fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator - **DECLARES_METHOD** -> fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator._FunRandomNewSubModesMessageDecorator__updateButtons (Runtime class dictionary)
- fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator - **DECLARES_METHOD** -> fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator._make (Runtime class dictionary)
- fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator - **DECLARES_METHOD** -> fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator.clear (Runtime class dictionary)
- fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator - **DECLARES_METHOD** -> fun_random.notification.decorators.FunRandomNewSubModesMessageDecorator._FunRandomNewSubModesMessageDecorator__updateSubModes (Runtime class dictionary)
- fun_random.notification.decorators.FunSubModesState - **INHERITS** -> __builtin__.object (Runtime class __bases__)