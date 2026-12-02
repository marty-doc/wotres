# gui.dog_tag_composer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.dog_tag_composer
- **Objects:** 31
- **Updated:** 2026-12-02 11:04:59

## Objects

### gui.dog_tag_composer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/dog_tag_composer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AssetSize", 
    "ComponentPurpose", 
    "ComponentViewType", 
    "DogTagComposerClient", 
    "Enum", 
    "LANGUAGE_CODE", 
    "R", 
    "SUPPORTED_LANGUAGES", 
    "ViewTypeToImageFolderMap", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "componentConfig", 
    "dogTagComposer", 
    "getLocalizePostfix", 
    "getResourceRoot", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.dog_tag_composer.AssetSize

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BIG", 
    "MINI", 
    "SMALL", 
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

### gui.dog_tag_composer.AssetSize._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.AssetSize"
}

**Additional Topics:** Equipment and Consumables

### gui.dog_tag_composer.ComponentPurpose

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

### gui.dog_tag_composer.ComponentPurpose._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.ComponentPurpose"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.dog_tag_composer.ComponentViewType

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

### gui.dog_tag_composer.ComponentViewType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.ComponentViewType"
}

### gui.dog_tag_composer.ComponentViewType.getTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.ComponentViewType"
}

### gui.dog_tag_composer.DogTagComposerClient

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

### gui.dog_tag_composer.DogTagComposerClient.getAnimationSrc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (animation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Animation, Client-Server Communication, Equipment and Consumables

### gui.dog_tag_composer.DogTagComposerClient.getBottomPlateImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (backgroundId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.dog_tag_composer.DogTagComposerClient.getComponentDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.dog_tag_composer.DogTagComposerClient.getComponentImage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.dog_tag_composer.DogTagComposerClient.getComponentImageFullPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, File System and Packages

### gui.dog_tag_composer.DogTagComposerClient.getComponentTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.dog_tag_composer.DogTagComposerClient.getComponentTitleRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.dog_tag_composer.DogTagComposerClient.getComponentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.dog_tag_composer.DogTagComposerClient.getDefaultBackgroundImageFullPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, File System and Packages

### gui.dog_tag_composer.DogTagComposerClient.getPurposeGroupRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (purposeGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.dog_tag_composer.DogTagComposerClient.getPurposeRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (purpose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.dog_tag_composer.DogTagComposerClient.getPurposeTooltipRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (purposeGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.dog_tag_composer.Enum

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

### gui.dog_tag_composer.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.Enum"
}

**Additional Topics:** Equipment and Consumables

### gui.dog_tag_composer.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.dog_tag_composer.Enum"
}

**Additional Topics:** Equipment and Consumables

### gui.dog_tag_composer.LANGUAGE_CODE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

107515

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.dog_tag_composer.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.dog_tag_composer._logger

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

### gui.dog_tag_composer.componentConfig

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

### gui.dog_tag_composer.dogTagComposer

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Equipment and Consumables

### gui.dog_tag_composer.getLocalizePostfix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.dog_tag_composer.getResourceRoot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

## Relationships

- gui.dog_tag_composer.ComponentPurpose - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.dog_tag_composer.ComponentPurpose - **DECLARES_METHOD** -> gui.dog_tag_composer.ComponentPurpose._member_type_ (Runtime class dictionary)
- gui.dog_tag_composer.AssetSize - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.dog_tag_composer.AssetSize - **DECLARES_METHOD** -> gui.dog_tag_composer.AssetSize._member_type_ (Runtime class dictionary)
- gui.dog_tag_composer - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.dog_tag_composer.DogTagComposerClient - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.dog_tag_composer.DogTagComposerClient.getComponentImage (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.dog_tag_composer.DogTagComposerClient.getPurposeGroupRes (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.dog_tag_composer.DogTagComposerClient.getComponentType (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.dog_tag_composer.DogTagComposerClient.getDefaultBackgroundImageFullPath (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.dog_tag_composer.DogTagComposerClient.getPurposeTooltipRes (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.dog_tag_composer.DogTagComposerClient.getComponentTitleRes (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.dog_tag_composer.DogTagComposerClient.getBottomPlateImage (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.dog_tag_composer.DogTagComposerClient.getComponentTitle (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.dog_tag_composer.DogTagComposerClient.getPurposeRes (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.dog_tag_composer.DogTagComposerClient.getAnimationSrc (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.dog_tag_composer.DogTagComposerClient.getComponentImageFullPath (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient - **DECLARES_METHOD** -> gui.dog_tag_composer.DogTagComposerClient.getComponentDescription (Runtime class dictionary)
- gui.dog_tag_composer.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.dog_tag_composer.Enum - **DECLARES_METHOD** -> gui.dog_tag_composer.Enum._member_type_ (Runtime class dictionary)
- gui.dog_tag_composer.Enum - **DECLARES_METHOD** -> gui.dog_tag_composer.Enum._convert (Runtime class dictionary)
- gui.dog_tag_composer.ComponentViewType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.dog_tag_composer.ComponentViewType - **DECLARES_METHOD** -> gui.dog_tag_composer.ComponentViewType._member_type_ (Runtime class dictionary)
- gui.dog_tag_composer.ComponentViewType - **DECLARES_METHOD** -> gui.dog_tag_composer.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.dog_tag_composer - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- gui.dog_tag_composer - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.dog_tag_composer - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.dog_tag_composer - **EXPOSES_RUNTIME_INSTANCE** -> gui.dog_tag_composer.DogTagComposerClient (Instance found in module global namespace)
- gui.dog_tag_composer - **IMPORTS** -> typing (Runtime module namespace reference)