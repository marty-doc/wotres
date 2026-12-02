# tutorial.settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial.settings
- **Objects:** 43
- **Updated:** 2026-12-02 11:23:10

## Objects

### tutorial.settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BONUSES_REFS_FILE_PATH", 
    "DOC_DIRECTORY", 
    "INITIAL_FLAG", 
    "SoftException", 
    "TUTORIAL_BATTLE_DISPATCHER", 
    "TUTORIAL_CHAPTER_PARSER", 
    "TUTORIAL_DESCRIPTOR_PARSER", 
    "TUTORIAL_LOBBY_DISPATCHER", 
    "TUTORIAL_SETTINGS", 
    "TUTORIAL_VERSION", 
    "_ClassPath", 
    "_SettingsCollection", 
    "_SettingsDesc", 
    "absolute_import", 
    "createSettingsCollection", 
    "createTutorialElement", 
    "namedtuple", 
    "viewitems"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings.BONUSES_REFS_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/tutorial_docs/bonuses-refs.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Resources and Configuration, XML and Game Configuration

### tutorial.settings.DOC_DIRECTORY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/tutorial_docs

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Resources and Configuration, XML and Game Configuration

### tutorial.settings.INITIAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CHAPTER_RESOLVED", 
    "GUI_LOADED", 
    "INITIALIZED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings.SoftException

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

**Additional Topics:** Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### tutorial.settings.TUTORIAL_BATTLE_DISPATCHER

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "module", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "clazz", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "args", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "tutorial.settings._ClassPath"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### tutorial.settings.TUTORIAL_CHAPTER_PARSER

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "module", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "clazz", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "args", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "tutorial.settings._ClassPath"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings.TUTORIAL_DESCRIPTOR_PARSER

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "module", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "clazz", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "args", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "tutorial.settings._ClassPath"
}

**Additional Topics:** XML and Game Configuration, Python API and Object Model, Resources and Configuration

### tutorial.settings.TUTORIAL_LOBBY_DISPATCHER

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "module", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "clazz", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "args", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "tutorial.settings._ClassPath"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings.TUTORIAL_SETTINGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "SALES_TRIGGERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings.TUTORIAL_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.4.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings._ClassPath

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ClassPath(module, clazz, args)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "clazz", 
    "module"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** File System and Packages, Resources and Configuration, XML and Game Configuration

### tutorial.settings._ClassPath._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.settings._ClassPath"
}

**Additional Topics:** File System and Packages, Resources and Configuration, XML and Game Configuration

### tutorial.settings._ClassPath._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ClassPath object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.settings._ClassPath"
}

**Additional Topics:** File System and Packages, Resources and Configuration, XML and Game Configuration

### tutorial.settings._ClassPath._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ClassPath object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.settings._ClassPath"
}

**Additional Topics:** File System and Packages, Resources and Configuration, XML and Game Configuration

### tutorial.settings._ClassPath.args

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._ClassPath"
}

**Additional Topics:** File System and Packages, Resources and Configuration, XML and Game Configuration

### tutorial.settings._ClassPath.clazz

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._ClassPath"
}

**Additional Topics:** File System and Packages, Resources and Configuration, XML and Game Configuration

### tutorial.settings._ClassPath.module

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._ClassPath"
}

**Additional Topics:** File System and Packages, Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getSettings", 
    "init"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsCollection.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.settings._SettingsCollection"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsCollection.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clazz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.settings._SettingsCollection"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsDesc

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_SettingsDesc(id, enabled, cacheEnabled, hintsEnabled, findChapterInCache, space, descriptorPath, descriptorParser, reqs, ctrl, gui, dispatcher, exParsers, chapterParser)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cacheEnabled", 
    "chapterParser", 
    "ctrl", 
    "descriptorParser", 
    "descriptorPath", 
    "dispatcher", 
    "enabled", 
    "exParsers", 
    "findChapterInCache", 
    "gui", 
    "hintsEnabled", 
    "id", 
    "reqs", 
    "space"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** XML and Game Configuration, File System and Packages, User Interface, Python API and Object Model

### tutorial.settings._SettingsDesc._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.settings._SettingsDesc"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsDesc._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _SettingsDesc object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.settings._SettingsDesc"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsDesc._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _SettingsDesc object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.settings._SettingsDesc"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsDesc.cacheEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsDesc.chapterParser

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 13

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsDesc.ctrl

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsDesc.descriptorParser

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

**Additional Topics:** XML and Game Configuration, Python API and Object Model, Resources and Configuration

### tutorial.settings._SettingsDesc.descriptorPath

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

**Additional Topics:** XML and Game Configuration, File System and Packages, Python API and Object Model, Resources and Configuration

### tutorial.settings._SettingsDesc.dispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 11

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsDesc.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsDesc.exParsers

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 12

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsDesc.findChapterInCache

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsDesc.gui

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsDesc.hintsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsDesc.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsDesc.reqs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings._SettingsDesc.space

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.settings._SettingsDesc"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings.createSettingsCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings.createTutorialElement

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.settings.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- tutorial.settings.TUTORIAL_SETTINGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.settings.INITIAL_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.settings - **EXPOSES_RUNTIME_INSTANCE** -> tutorial.settings._ClassPath (Instance found in module global namespace)
- tutorial.settings - **EXPOSES_RUNTIME_INSTANCE** -> tutorial.settings._ClassPath (Instance found in module global namespace)
- tutorial.settings._SettingsDesc - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- tutorial.settings._SettingsDesc - **DECLARES_PROPERTY** -> tutorial.settings._SettingsDesc.exParsers (Runtime property descriptor)
- tutorial.settings._SettingsDesc - **DECLARES_PROPERTY** -> tutorial.settings._SettingsDesc.chapterParser (Runtime property descriptor)
- tutorial.settings._SettingsDesc - **DECLARES_PROPERTY** -> tutorial.settings._SettingsDesc.ctrl (Runtime property descriptor)
- tutorial.settings._SettingsDesc - **DECLARES_METHOD** -> tutorial.settings._SettingsDesc._make (Runtime class dictionary)
- tutorial.settings._SettingsDesc - **DECLARES_PROPERTY** -> tutorial.settings._SettingsDesc.findChapterInCache (Runtime property descriptor)
- tutorial.settings._SettingsDesc - **DECLARES_METHOD** -> tutorial.settings._SettingsDesc._replace (Runtime class dictionary)
- tutorial.settings._SettingsDesc - **DECLARES_METHOD** -> tutorial.settings._SettingsDesc._asdict (Runtime class dictionary)
- tutorial.settings._SettingsDesc - **DECLARES_PROPERTY** -> tutorial.settings._SettingsDesc.descriptorParser (Runtime property descriptor)
- tutorial.settings._SettingsDesc - **DECLARES_PROPERTY** -> tutorial.settings._SettingsDesc.reqs (Runtime property descriptor)
- tutorial.settings._SettingsDesc - **DECLARES_PROPERTY** -> tutorial.settings._SettingsDesc.id (Runtime property descriptor)
- tutorial.settings._SettingsDesc - **DECLARES_PROPERTY** -> tutorial.settings._SettingsDesc.cacheEnabled (Runtime property descriptor)
- tutorial.settings._SettingsDesc - **DECLARES_PROPERTY** -> tutorial.settings._SettingsDesc.space (Runtime property descriptor)
- tutorial.settings._SettingsDesc - **DECLARES_PROPERTY** -> tutorial.settings._SettingsDesc.gui (Runtime property descriptor)
- tutorial.settings._SettingsDesc - **DECLARES_PROPERTY** -> tutorial.settings._SettingsDesc.enabled (Runtime property descriptor)
- tutorial.settings._SettingsDesc - **DECLARES_PROPERTY** -> tutorial.settings._SettingsDesc.dispatcher (Runtime property descriptor)
- tutorial.settings._SettingsDesc - **DECLARES_PROPERTY** -> tutorial.settings._SettingsDesc.descriptorPath (Runtime property descriptor)
- tutorial.settings._SettingsDesc - **DECLARES_PROPERTY** -> tutorial.settings._SettingsDesc.hintsEnabled (Runtime property descriptor)
- tutorial.settings._SettingsCollection - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- tutorial.settings._SettingsCollection - **DECLARES_METHOD** -> tutorial.settings._SettingsCollection.getSettings (Runtime class dictionary)
- tutorial.settings._SettingsCollection - **DECLARES_METHOD** -> tutorial.settings._SettingsCollection.init (Runtime class dictionary)
- tutorial.settings._ClassPath - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- tutorial.settings._ClassPath - **DECLARES_METHOD** -> tutorial.settings._ClassPath._make (Runtime class dictionary)
- tutorial.settings._ClassPath - **DECLARES_PROPERTY** -> tutorial.settings._ClassPath.args (Runtime property descriptor)
- tutorial.settings._ClassPath - **DECLARES_PROPERTY** -> tutorial.settings._ClassPath.module (Runtime property descriptor)
- tutorial.settings._ClassPath - **DECLARES_PROPERTY** -> tutorial.settings._ClassPath.clazz (Runtime property descriptor)
- tutorial.settings._ClassPath - **DECLARES_METHOD** -> tutorial.settings._ClassPath._replace (Runtime class dictionary)
- tutorial.settings._ClassPath - **DECLARES_METHOD** -> tutorial.settings._ClassPath._asdict (Runtime class dictionary)
- tutorial.settings - **EXPOSES_RUNTIME_INSTANCE** -> tutorial.settings._ClassPath (Instance found in module global namespace)
- tutorial.settings.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- tutorial.settings - **EXPOSES_RUNTIME_INSTANCE** -> tutorial.settings._ClassPath (Instance found in module global namespace)