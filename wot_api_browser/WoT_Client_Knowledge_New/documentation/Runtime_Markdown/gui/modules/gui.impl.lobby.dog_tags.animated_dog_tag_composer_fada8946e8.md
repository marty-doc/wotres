# gui.impl.lobby.dog_tags.animated_dog_tag_composer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.dog_tags.animated_dog_tag_composer
- **Objects:** 47
- **Updated:** 2026-12-02 11:11:51

## Objects

### gui.impl.lobby.dog_tags.animated_dog_tag_composer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dog_tags/animated_dog_tag_composer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AnimatedDogTagComponent", 
    "AnimatedDogTagComposer", 
    "ComponentPurpose", 
    "ComponentViewType", 
    "DogTagComposerLobby", 
    "LUI_RULES", 
    "_logger", 
    "componentConfig", 
    "defaultdict", 
    "fillAdvancedAchievementModel", 
    "getAchievementByID", 
    "logging", 
    "typing", 
    "userSettings"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getAnimation", 
    "getIsSelected", 
    "getIsShowInPrebattle", 
    "getRequiredAchievementType", 
    "requiredAchievement", 
    "setAnimation", 
    "setIsSelected", 
    "setIsShowInPrebattle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.dog_tags.dt_dog_tag.DtDogTag"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.getAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.getIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.getIsShowInPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.getRequiredAchievementType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.requiredAchievement

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.setAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.setIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.setIsShowInPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_fillItemsArray", 
    "fillAnimatedDogTags", 
    "fillEntryPoint", 
    "fillModel", 
    "fillRequiredAchievement", 
    "getInitialIndex", 
    "getSelectedDogTag"
  ], 
  "bases": [
    "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer._fillItemsArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsArray, components, unlockedIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.fillAnimatedDogTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.fillEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.fillModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.fillRequiredAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, unlockKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.getInitialIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsArray, backgroundId, engravingId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.getSelectedDogTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentPurpose

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BASE", 
    "COUPLED", 
    "DEDICATION", 
    "RANKED_SKILL", 
    "SKILL", 
    "TRIUMPH", 
    "TRIUMPH_MEDAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentPurpose._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentPurpose"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentViewType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTabIdx"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentViewType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentViewType"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentViewType.getTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentViewType"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_DogTagComposerLobby__getComponentProgress", 
    "_DogTagComposerLobby__getUnlockThresholdForGrade", 
    "_createSection", 
    "_fillComponentModel", 
    "_fillItems", 
    "_fillSectionArray", 
    "_getCorrespondingCompModel", 
    "_getDossier", 
    "_getSortedKeys", 
    "_getVisibleComponents", 
    "_limitedUIController", 
    "fillEntryPoint", 
    "fillGrid", 
    "fillModel", 
    "getSelectedDogTag", 
    "isDogTagEquipped", 
    "lobbyContext", 
    "updateComponentModel"
  ], 
  "bases": [
    "gui.dog_tag_composer.DogTagComposerClient"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compId, grade)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._createSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components, unlockedIds, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._fillComponentModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._fillItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components, itemsArray, unlocked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._fillSectionArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, components, unlockedComponents, sectionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._getCorrespondingCompModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (viewModel, comp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._getDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._getSortedKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._getVisibleComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (unlockedComponents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.fillEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.fillGrid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.fillModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.getSelectedDogTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.isDogTagEquipped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dogTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.updateComponentModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.componentConfig

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.defaultdict"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.fillAdvancedAchievementModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.getAchievementByID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- gui.impl.lobby.dog_tags.animated_dog_tag_composer.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.defaultdict - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.defaultdict.copy (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentPurpose - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentPurpose - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentPurpose._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby - **INHERITS** -> gui.dog_tag_composer.DogTagComposerClient (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._getSortedKeys (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._fillItems (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.fillGrid (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._fillSectionArray (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._getVisibleComponents (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.updateComponentModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._createSection (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._getDossier (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._getCorrespondingCompModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.fillEntryPoint (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.fillModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.getSelectedDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.isDogTagEquipped (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._fillComponentModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent - **INHERITS** -> gui.impl.gen.view_models.views.lobby.dog_tags.dt_dog_tag.DtDogTag (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.setAnimation (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.setIsShowInPrebattle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.getIsShowInPrebattle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.getAnimation (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.requiredAchievement (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.getRequiredAchievementType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer - **IMPORTS** -> gui.server_events.settings (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer - **INHERITS** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.fillAnimatedDogTags (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.fillEntryPoint (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.getInitialIndex (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.fillRequiredAchievement (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.getSelectedDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.fillModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer._fillItemsArray (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentViewType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentViewType - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentViewType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentViewType - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer - **IMPORTS** -> typing (Runtime module namespace reference)