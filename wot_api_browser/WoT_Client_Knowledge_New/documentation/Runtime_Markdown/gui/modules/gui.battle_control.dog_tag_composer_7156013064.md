# gui.battle_control.dog_tag_composer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.battle_control.dog_tag_composer
- **Objects:** 33
- **Updated:** 2026-12-02 11:04:19

## Objects

### gui.battle_control.dog_tag_composer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/dog_tag_composer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ComponentPurpose", 
    "ComponentViewType", 
    "DisplayableDogTag", 
    "DogTagComposerClient", 
    "DogTagComposerInBattleGF", 
    "DogTagComposerInBattleSF", 
    "STARTING_GRADE_OFFSET", 
    "absolute_import", 
    "formatComponentValue", 
    "getLanguageCode", 
    "layoutComposer"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.dog_tag_composer.ComponentPurpose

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.dog_tag_composer.ComponentPurpose._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.ComponentPurpose"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.dog_tag_composer.ComponentViewType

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

### gui.battle_control.dog_tag_composer.ComponentViewType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.ComponentViewType"
}

### gui.battle_control.dog_tag_composer.ComponentViewType.getTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.ComponentViewType"
}

### gui.battle_control.dog_tag_composer.DisplayableDogTag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "fromDict", 
    "getClanTag", 
    "getComponentByType", 
    "getNickName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DisplayableDogTag.fromDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dtDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DisplayableDogTag"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DisplayableDogTag.getClanTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DisplayableDogTag"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DisplayableDogTag.getComponentByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DisplayableDogTag"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DisplayableDogTag.getNickName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DisplayableDogTag"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DogTagComposerClient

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getAnimationSrc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (animation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Animation, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getBottomPlateImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (backgroundId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentImage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentImageFullPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentTitleRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getDefaultBackgroundImageFullPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, File System and Packages

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getPurposeGroupRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (purposeGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getPurposeRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (purpose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getPurposeTooltipRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (purposeGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DogTagComposerInBattleGF

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "fillModel"
  ], 
  "bases": [
    "gui.dog_tag_composer.DogTagComposerClient"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DogTagComposerInBattleGF.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, dogTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerInBattleGF"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getModel", 
    "getModelFromDict"
  ], 
  "bases": [
    "gui.dog_tag_composer.DogTagComposerClient"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF.getModelFromDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dogTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_control.dog_tag_composer.STARTING_GRADE_OFFSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.dog_tag_composer.formatComponentValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.dog_tag_composer.getLanguageCode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.dog_tag_composer.layoutComposer

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- gui.battle_control.dog_tag_composer.ComponentPurpose - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.dog_tag_composer.ComponentPurpose - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.ComponentPurpose._member_type_ (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DisplayableDogTag - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.dog_tag_composer.DisplayableDogTag - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DisplayableDogTag.getComponentByType (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DisplayableDogTag - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DisplayableDogTag.getClanTag (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DisplayableDogTag - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DisplayableDogTag.getNickName (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DisplayableDogTag - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DisplayableDogTag.fromDict (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentImage (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DogTagComposerClient.getPurposeGroupRes (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentType (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DogTagComposerClient.getDefaultBackgroundImageFullPath (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DogTagComposerClient.getPurposeTooltipRes (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentTitleRes (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DogTagComposerClient.getBottomPlateImage (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentTitle (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DogTagComposerClient.getPurposeRes (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DogTagComposerClient.getAnimationSrc (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentImageFullPath (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentDescription (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerInBattleGF - **INHERITS** -> gui.dog_tag_composer.DogTagComposerClient (Runtime class __bases__)
- gui.battle_control.dog_tag_composer.DogTagComposerInBattleGF - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DogTagComposerInBattleGF.fillModel (Runtime class dictionary)
- gui.battle_control.dog_tag_composer - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF (Instance found in module global namespace)
- gui.battle_control.dog_tag_composer.ComponentViewType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.dog_tag_composer.ComponentViewType - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.ComponentViewType._member_type_ (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.ComponentViewType - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF - **INHERITS** -> gui.dog_tag_composer.DogTagComposerClient (Runtime class __bases__)
- gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF.getModel (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF - **DECLARES_METHOD** -> gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF.getModelFromDict (Runtime class dictionary)