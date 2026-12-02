# ExtensionsManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/ExtensionsManager
- **Objects:** 29
- **Updated:** 2026-12-02 10:56:50

## Objects

### ExtensionsManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/ExtensionsManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "Extension", 
    "ExtensionsManager", 
    "ResMgr", 
    "_EXTENSIONS_ABS_DIR", 
    "_EXTENSIONS_RELATIVE_DIR", 
    "_EXTENSION_IMPORT_PATHS", 
    "_EXTENSION_PATH_TEMPLATE", 
    "_EXT_FORMATTER", 
    "_EXT_FORMATTER_ARGUMENT", 
    "_SETTINGS_FORMATTER", 
    "absolute_import", 
    "g_extensionsManager", 
    "makeExtensionPath", 
    "namedtuple"
  ]
}

### ExtensionsManager.Extension

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Extension(path, name, isEnabled, dirName, personality, commonPersonality, editorPersonality)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "commonPersonality", 
    "dirName", 
    "editorPersonality", 
    "isEnabled", 
    "name", 
    "path", 
    "personality"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** File System and Packages

### ExtensionsManager.Extension._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.Extension._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Extension object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.Extension._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Extension object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.Extension.commonPersonality

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.Extension.dirName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.Extension.editorPersonality

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.Extension.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.Extension.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.Extension.path

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.Extension"
}

**Additional Topics:** File System and Packages

### ExtensionsManager.Extension.personality

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.ExtensionsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_extensions", 
    "_getExtensionsDirList", 
    "_readExtension", 
    "_readExtensions", 
    "activeExtensions", 
    "activePaths", 
    "extensions", 
    "getExtensionPath", 
    "hasExtensions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ExtensionsManager.ExtensionsManager._getExtensionsDirList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtensionsManager.ExtensionsManager"
}

**Additional Topics:** Localization and Text

### ExtensionsManager.ExtensionsManager._readExtension

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (root)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtensionsManager.ExtensionsManager"
}

### ExtensionsManager.ExtensionsManager._readExtensions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtensionsManager.ExtensionsManager"
}

### ExtensionsManager.ExtensionsManager.activeExtensions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.ExtensionsManager"
}

### ExtensionsManager.ExtensionsManager.activePaths

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.ExtensionsManager"
}

**Additional Topics:** File System and Packages

### ExtensionsManager.ExtensionsManager.extensions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.ExtensionsManager"
}

### ExtensionsManager.ExtensionsManager.getExtensionPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtensionsManager.ExtensionsManager"
}

**Additional Topics:** File System and Packages, Localization and Text

### ExtensionsManager.ExtensionsManager.hasExtensions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtensionsManager.ExtensionsManager"
}

### ExtensionsManager._EXTENSIONS_ABS_DIR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

res/wot_ext

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### ExtensionsManager._EXTENSIONS_RELATIVE_DIR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../wot_ext

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### ExtensionsManager._EXTENSION_PATH_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{root}/{extension}/{path}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages

### ExtensionsManager._EXT_FORMATTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

@(EXTENSION)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### ExtensionsManager._EXT_FORMATTER_ARGUMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

EXTENSION

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### ExtensionsManager._SETTINGS_FORMATTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

@({})

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ExtensionsManager.makeExtensionPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extension, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### ExtensionsManager.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- ExtensionsManager.Extension - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- ExtensionsManager.Extension - **DECLARES_METHOD** -> ExtensionsManager.Extension._make (Runtime class dictionary)
- ExtensionsManager.Extension - **DECLARES_PROPERTY** -> ExtensionsManager.Extension.editorPersonality (Runtime property descriptor)
- ExtensionsManager.Extension - **DECLARES_METHOD** -> ExtensionsManager.Extension._replace (Runtime class dictionary)
- ExtensionsManager.Extension - **DECLARES_METHOD** -> ExtensionsManager.Extension._asdict (Runtime class dictionary)
- ExtensionsManager.Extension - **DECLARES_PROPERTY** -> ExtensionsManager.Extension.path (Runtime property descriptor)
- ExtensionsManager.Extension - **DECLARES_PROPERTY** -> ExtensionsManager.Extension.name (Runtime property descriptor)
- ExtensionsManager.Extension - **DECLARES_PROPERTY** -> ExtensionsManager.Extension.isEnabled (Runtime property descriptor)
- ExtensionsManager.Extension - **DECLARES_PROPERTY** -> ExtensionsManager.Extension.commonPersonality (Runtime property descriptor)
- ExtensionsManager.Extension - **DECLARES_PROPERTY** -> ExtensionsManager.Extension.dirName (Runtime property descriptor)
- ExtensionsManager.Extension - **DECLARES_PROPERTY** -> ExtensionsManager.Extension.personality (Runtime property descriptor)
- ExtensionsManager - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- ExtensionsManager.ExtensionsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ExtensionsManager.ExtensionsManager - **DECLARES_PROPERTY** -> ExtensionsManager.ExtensionsManager.activePaths (Runtime property descriptor)
- ExtensionsManager.ExtensionsManager - **DECLARES_METHOD** -> ExtensionsManager.ExtensionsManager._readExtension (Runtime class dictionary)
- ExtensionsManager.ExtensionsManager - **DECLARES_METHOD** -> ExtensionsManager.ExtensionsManager.hasExtensions (Runtime class dictionary)
- ExtensionsManager.ExtensionsManager - **DECLARES_METHOD** -> ExtensionsManager.ExtensionsManager._readExtensions (Runtime class dictionary)
- ExtensionsManager.ExtensionsManager - **DECLARES_PROPERTY** -> ExtensionsManager.ExtensionsManager.activeExtensions (Runtime property descriptor)
- ExtensionsManager.ExtensionsManager - **DECLARES_PROPERTY** -> ExtensionsManager.ExtensionsManager.extensions (Runtime property descriptor)
- ExtensionsManager.ExtensionsManager - **DECLARES_METHOD** -> ExtensionsManager.ExtensionsManager.getExtensionPath (Runtime class dictionary)
- ExtensionsManager.ExtensionsManager - **DECLARES_METHOD** -> ExtensionsManager.ExtensionsManager._getExtensionsDirList (Runtime class dictionary)
- ExtensionsManager - **IMPORTS** -> BigWorld (Runtime module namespace reference)