# gui.impl.lobby.dog_tags.dog_tag_composer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.dog_tags.dog_tag_composer
- **Objects:** 180
- **Updated:** 2026-12-02 11:11:53

## Objects

### gui.impl.lobby.dog_tags.dog_tag_composer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "BackgroundSection", 
    "ComponentPurpose", 
    "ComponentViewType", 
    "CoupledSection", 
    "DictIterator", 
    "DogTagComposerClient", 
    "DogTagComposerLobby", 
    "DogTagModel", 
    "DtComponent", 
    "DtGridSection", 
    "EngravingSection", 
    "Enum", 
    "IItemsCache", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "IN_SECTION_ORDER_WEIGHT", 
    "LUI_RULES", 
    "NO_PROGRESS", 
    "PURPOSE_TO_TOOLTIP_PURPOSE_GROUP_MAP", 
    "SECTION_BY_PURPOSE", 
    "SECTION_ORDER_MAP", 
    "SECTION_TYPE_BY_COMPONENT_VIEW_TYPE", 
    "SectionType", 
    "SourceData", 
    "TooltipPurposeGroup", 
    "_logger", 
    "componentConfig", 
    "customRound", 
    "defaultdict", 
    "dependency", 
    "formatComponentValue", 
    "getCoupledDogTagProgress", 
    "getLanguageCode", 
    "logging", 
    "replace_none_kwargs", 
    "typing", 
    "userSettings"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.BackgroundSection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.BackgroundSection._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.BackgroundSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.ComponentPurpose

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

### gui.impl.lobby.dog_tags.dog_tag_composer.ComponentPurpose._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ComponentPurpose"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.ComponentViewType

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

### gui.impl.lobby.dog_tags.dog_tag_composer.ComponentViewType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ComponentViewType"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ComponentViewType.getTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ComponentViewType"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.CoupledSection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "Animated", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.CoupledSection._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.CoupledSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_dict", 
    "get", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "MAX_NAME_LENGTH", 
    "getAnimationSrc", 
    "getBottomPlateImage", 
    "getComponentDescription", 
    "getComponentImage", 
    "getComponentImageFullPath", 
    "getComponentTitle", 
    "getComponentTitleRes", 
    "getComponentType", 
    "getDefaultBackgroundImageFullPath", 
    "getPurposeGroupRes", 
    "getPurposeRes", 
    "getPurposeTooltipRes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getAnimationSrc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (animation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Animation, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getBottomPlateImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (backgroundId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentImage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentImageFullPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, File System and Packages

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentTitleRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getDefaultBackgroundImageFullPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, File System and Packages

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getPurposeGroupRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (purposeGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getPurposeRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (purpose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getPurposeTooltipRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (purposeGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby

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

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compId, grade)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._createSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components, unlockedIds, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._fillComponentModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._fillItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components, itemsArray, unlocked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._fillSectionArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, components, unlockedComponents, sectionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._getCorrespondingCompModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (viewModel, comp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._getDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._getSortedKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._getVisibleComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (unlockedComponents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.fillEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.fillGrid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.fillModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.getSelectedDogTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.isDogTagEquipped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dogTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.updateComponentModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getBackground", 
    "getCounter", 
    "getEngraving", 
    "getIsEmptyCounter", 
    "getIsHighlighted", 
    "getIsSelected", 
    "onClick", 
    "setBackground", 
    "setCounter", 
    "setEngraving", 
    "setIsEmptyCounter", 
    "setIsHighlighted", 
    "setIsSelected"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getEngraving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getIsEmptyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getIsHighlighted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setEngraving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setIsEmptyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setIsHighlighted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_initialize", 
    "getCurrentGrade", 
    "getCurrentGradeValue", 
    "getCurrentProgress", 
    "getDisplayableProgress", 
    "getId", 
    "getIsDemoted", 
    "getIsDeprecated", 
    "getIsExternalUnlockOnly", 
    "getIsLocked", 
    "getIsNew", 
    "getNextGradeValue", 
    "getProgressNumberType", 
    "getPurpose", 
    "getType", 
    "setCurrentGrade", 
    "setCurrentGradeValue", 
    "setCurrentProgress", 
    "setDisplayableProgress", 
    "setId", 
    "setIsDemoted", 
    "setIsDeprecated", 
    "setIsExternalUnlockOnly", 
    "setIsLocked", 
    "setIsNew", 
    "setNextGradeValue", 
    "setProgressNumberType", 
    "setPurpose", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getCurrentGrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getCurrentGradeValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getDisplayableProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsDemoted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsDeprecated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsExternalUnlockOnly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getNextGradeValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getProgressNumberType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getPurpose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setCurrentGrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setCurrentGradeValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setDisplayableProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsDemoted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsDeprecated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsExternalUnlockOnly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setNextGradeValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setProgressNumberType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setPurpose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "getItemsType", 
    "getTitle", 
    "getTooltipDescription", 
    "getTooltipTitle", 
    "setItems", 
    "setTitle", 
    "setTooltipDescription", 
    "setTooltipTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getTooltipDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getTooltipTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.setItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.setTooltipDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.setTooltipTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.EngravingSection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEDICATION", 
    "SKILL", 
    "TRIUMPH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.EngravingSection._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.EngravingSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.Enum"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.Enum"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.NO_PROGRESS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.SectionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BACKGROUND", 
    "COUPLED", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.SectionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.SectionType"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tag_composer.SourceData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "DEPRECATED_ONLY", 
    "NON_DEPRECATED_ONLY", 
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

### gui.impl.lobby.dog_tags.dog_tag_composer.SourceData._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.SourceData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.TooltipPurposeGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEDICATION", 
    "SEASON", 
    "TRIUMPH", 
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

### gui.impl.lobby.dog_tags.dog_tag_composer.TooltipPurposeGroup._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.TooltipPurposeGroup"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer._logger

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

### gui.impl.lobby.dog_tags.dog_tag_composer.componentConfig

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

### gui.impl.lobby.dog_tags.dog_tag_composer.customRound

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.defaultdict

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

### gui.impl.lobby.dog_tags.dog_tag_composer.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.defaultdict"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.formatComponentValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.getCoupledDogTagProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (accDossierDescr, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tag_composer.getLanguageCode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tag_composer.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.lobby.dog_tags.dog_tag_composer.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.defaultdict - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.defaultdict.copy (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ComponentPurpose - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.ComponentPurpose - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ComponentPurpose._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby - **INHERITS** -> gui.dog_tag_composer.DogTagComposerClient (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._getSortedKeys (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._fillItems (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.fillGrid (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._fillSectionArray (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._getVisibleComponents (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.updateComponentModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._createSection (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._getDossier (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._getCorrespondingCompModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.fillEntryPoint (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.fillModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.getSelectedDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.isDogTagEquipped (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._fillComponentModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setEngraving (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setCounter (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getBackground (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getEngraving (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setIsEmptyCounter (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setIsHighlighted (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getIsHighlighted (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getIsEmptyCounter (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setBackground (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getCounter (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.isInited (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.version (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.setItems (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.setTooltipTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getItems (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.setTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.setTooltipDescription (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getItemsType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getTooltipDescription (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getTooltipTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.CoupledSection - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.CoupledSection - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.CoupledSection._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.dog_tag_composer.SourceData - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.SourceData - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.SourceData._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.SectionType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.SectionType - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.SectionType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tag_composer.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer - **IMPORTS** -> gui.server_events.settings (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tag_composer.ComponentViewType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.ComponentViewType - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ComponentViewType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ComponentViewType - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentImage (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getPurposeGroupRes (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getDefaultBackgroundImageFullPath (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getPurposeTooltipRes (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentTitleRes (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getBottomPlateImage (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getPurposeRes (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getAnimationSrc (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentImageFullPath (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentDescription (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.Enum - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.Enum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.Enum - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.EngravingSection - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.EngravingSection - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.EngravingSection._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.TooltipPurposeGroup - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.TooltipPurposeGroup - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.TooltipPurposeGroup._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.dog_tag_composer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.get (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.keys (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.items (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.values (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.iterkeys (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.itervalues (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.iteritems (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsDemoted (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setNextGradeValue (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsLocked (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsNew (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsDeprecated (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getProgressNumberType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setDisplayableProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsNew (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getId (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsExternalUnlockOnly (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getCurrentGradeValue (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setPurpose (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getNextGradeValue (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsDemoted (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsDeprecated (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setCurrentGradeValue (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsLocked (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setCurrentGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsExternalUnlockOnly (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getCurrentGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getPurpose (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setProgressNumberType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getDisplayableProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setId (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tag_composer.BackgroundSection - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.BackgroundSection - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_composer.BackgroundSection._member_type_ (Runtime class dictionary)