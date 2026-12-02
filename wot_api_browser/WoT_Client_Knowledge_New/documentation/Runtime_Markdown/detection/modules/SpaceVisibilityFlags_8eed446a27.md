# SpaceVisibilityFlags

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Detection and Visibility
- **Identifier:** REPL://module/SpaceVisibilityFlags
- **Objects:** 20
- **Updated:** 2026-12-02 10:57:05

## Objects

### SpaceVisibilityFlags

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/SpaceVisibilityFlags.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ARENA_GAMEPLAY_IDS", 
    "HANGAR_VISIBILITY_TAGS", 
    "LOG_WARNING", 
    "ResMgr", 
    "SoftException", 
    "SpaceVisibilityFlags", 
    "SpaceVisibilityFlagsFactory", 
    "_openSection", 
    "absolute_import", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables

### SpaceVisibilityFlags.HANGAR_VISIBILITY_TAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL_BITS_DEFAULT", 
    "FIRST_BIT_RANKED", 
    "FIRST_BIT_REGIONS", 
    "IDS", 
    "LAYERS", 
    "NAMES", 
    "RANKED_TAGS", 
    "REGIONS"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### SpaceVisibilityFlags.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### SpaceVisibilityFlags.ResMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### SpaceVisibilityFlags.ResMgr.addToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ftPath, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpaceVisibilityFlags.ResMgr"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### SpaceVisibilityFlags.ResMgr.findFirstPathOccurrence

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpaceVisibilityFlags.ResMgr"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### SpaceVisibilityFlags.ResMgr.isInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpaceVisibilityFlags.ResMgr"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### SpaceVisibilityFlags.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpaceVisibilityFlags.ResMgr"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, XML and Game Configuration

### SpaceVisibilityFlags.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpaceVisibilityFlags.ResMgr"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### SpaceVisibilityFlags.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### SpaceVisibilityFlags.SpaceVisibilityFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "FLAGS_CONFIG_SECTION", 
    "_CONFIG_DIRECTORY", 
    "_CONFIG_FILE", 
    "_ERROR_BIT_INDEX", 
    "_HANGAR_CONFIG_SECTION", 
    "_SERVER_FLAGS_NUMBER", 
    "_SpaceVisibilityFlags__formMapping", 
    "_SpaceVisibilityFlags__formSettingPath", 
    "_SpaceVisibilityFlags__isHangarSpace", 
    "getMaskForGameplayID", 
    "getMaskForGameplayIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__formMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flagsSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlags"
}

**Additional Topics:** Equipment and Consumables

### SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__formSettingPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlags"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__isHangarSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (settingsSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlags"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### SpaceVisibilityFlags.SpaceVisibilityFlags.getMaskForGameplayID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameplayID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlags"
}

**Additional Topics:** Equipment and Consumables

### SpaceVisibilityFlags.SpaceVisibilityFlags.getMaskForGameplayIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameplayIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlags"
}

**Additional Topics:** Equipment and Consumables

### SpaceVisibilityFlags.SpaceVisibilityFlagsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_g_cache", 
    "create"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### SpaceVisibilityFlags.SpaceVisibilityFlagsFactory.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlagsFactory"
}

**Additional Topics:** Equipment and Consumables

### SpaceVisibilityFlags._openSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration, XML and Game Configuration

### SpaceVisibilityFlags.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- SpaceVisibilityFlags.SpaceVisibilityFlagsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SpaceVisibilityFlags.SpaceVisibilityFlagsFactory - **DECLARES_METHOD** -> SpaceVisibilityFlags.SpaceVisibilityFlagsFactory.create (Runtime class dictionary)
- SpaceVisibilityFlags.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SpaceVisibilityFlags.ResMgr - **DECLARES_METHOD** -> SpaceVisibilityFlags.ResMgr.isInCache (Runtime class dictionary)
- SpaceVisibilityFlags.ResMgr - **DECLARES_METHOD** -> SpaceVisibilityFlags.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- SpaceVisibilityFlags.ResMgr - **DECLARES_METHOD** -> SpaceVisibilityFlags.ResMgr.openSection (Runtime class dictionary)
- SpaceVisibilityFlags.ResMgr - **DECLARES_METHOD** -> SpaceVisibilityFlags.ResMgr.purge (Runtime class dictionary)
- SpaceVisibilityFlags.ResMgr - **DECLARES_METHOD** -> SpaceVisibilityFlags.ResMgr.addToCache (Runtime class dictionary)
- SpaceVisibilityFlags.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- SpaceVisibilityFlags.SpaceVisibilityFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SpaceVisibilityFlags.SpaceVisibilityFlags - **DECLARES_METHOD** -> SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__formSettingPath (Runtime class dictionary)
- SpaceVisibilityFlags.SpaceVisibilityFlags - **DECLARES_METHOD** -> SpaceVisibilityFlags.SpaceVisibilityFlags.getMaskForGameplayIDs (Runtime class dictionary)
- SpaceVisibilityFlags.SpaceVisibilityFlags - **DECLARES_METHOD** -> SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__isHangarSpace (Runtime class dictionary)
- SpaceVisibilityFlags.SpaceVisibilityFlags - **DECLARES_METHOD** -> SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__formMapping (Runtime class dictionary)
- SpaceVisibilityFlags.SpaceVisibilityFlags - **DECLARES_METHOD** -> SpaceVisibilityFlags.SpaceVisibilityFlags.getMaskForGameplayID (Runtime class dictionary)