# extension_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/extension_utils
- **Objects:** 32
- **Updated:** 2026-12-02 10:58:57

## Objects

### extension_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/extension_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "IS_BOT", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "LOG_CURRENT_EXCEPTION", 
    "READ_METHOD", 
    "ResMgr", 
    "SoftException", 
    "_CONTENT_TAG", 
    "_INCLUDE_BY_PATH_TAG", 
    "_INCLUDE_TAG", 
    "_MERGE_TAG", 
    "_MergeExtensionFile", 
    "_ROOT_TAG", 
    "_ResMrgMeta", 
    "_XML_NAMESPACE", 
    "absolute_import", 
    "g_extensionsManager", 
    "getRealmFilePath", 
    "importClass", 
    "importlib", 
    "isExtXML", 
    "makeMergeXMLString", 
    "mergeSection", 
    "rmgr", 
    "with_metaclass"
  ]
}

### extension_utils.IS_BOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### extension_utils.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### extension_utils.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### extension_utils.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### extension_utils.READ_METHOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "INCLUDE", 
    "INCLUDE_BY_PATH", 
    "MERGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### extension_utils.ResMgr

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

**Additional Topics:** Resources and Configuration

### extension_utils.ResMgr.addToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ftPath, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "extension_utils.ResMgr"
}

**Additional Topics:** Resources and Configuration

### extension_utils.ResMgr.findFirstPathOccurrence

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "extension_utils.ResMgr"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### extension_utils.ResMgr.isInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "extension_utils.ResMgr"
}

**Additional Topics:** Resources and Configuration

### extension_utils.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "extension_utils.ResMgr"
}

**Additional Topics:** Resources and Configuration, File System and Packages, XML and Game Configuration

### extension_utils.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "extension_utils.ResMgr"
}

**Additional Topics:** Resources and Configuration

### extension_utils.SoftException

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

**Additional Topics:** Logging and Diagnostics

### extension_utils._CONTENT_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

xmlref:content

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### extension_utils._INCLUDE_BY_PATH_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

xmlref:includeByPath

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages

### extension_utils._INCLUDE_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

xmlref:include

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### extension_utils._MERGE_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

xmlref:merge

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### extension_utils._MergeExtensionFile

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_attributeTag", 
    "_closeTag", 
    "_openTag", 
    "makeMergeXMLString", 
    "openSection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### extension_utils._MergeExtensionFile._attributeTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tag, attrName, attrValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "extension_utils._MergeExtensionFile"
}

**Additional Topics:** XML and Game Configuration

### extension_utils._MergeExtensionFile._closeTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "extension_utils._MergeExtensionFile"
}

### extension_utils._MergeExtensionFile._openTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "extension_utils._MergeExtensionFile"
}

### extension_utils._MergeExtensionFile.makeMergeXMLString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, xmlPaths, mergeType, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "extension_utils._MergeExtensionFile"
}

### extension_utils._MergeExtensionFile.openSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, xmlPath, mergeType, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "extension_utils._MergeExtensionFile"
}

**Additional Topics:** File System and Packages, Resources and Configuration, XML and Game Configuration

### extension_utils._ROOT_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

root

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### extension_utils._ResMrgMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### extension_utils._XML_NAMESPACE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

 xmlns:xmlref="http://bwt/xmlref"

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### extension_utils.getRealmFilePath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filepath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### extension_utils.importClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (classPath, defaultMod)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### extension_utils.isExtXML

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### extension_utils.makeMergeXMLString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPaths, mergeType, params)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### extension_utils.mergeSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath, mergeType, params)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### extension_utils.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

## Relationships

- extension_utils._MergeExtensionFile - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- extension_utils._MergeExtensionFile - **DECLARES_METHOD** -> extension_utils._MergeExtensionFile._openTag (Runtime class dictionary)
- extension_utils._MergeExtensionFile - **DECLARES_METHOD** -> extension_utils._MergeExtensionFile._closeTag (Runtime class dictionary)
- extension_utils._MergeExtensionFile - **DECLARES_METHOD** -> extension_utils._MergeExtensionFile.makeMergeXMLString (Runtime class dictionary)
- extension_utils._MergeExtensionFile - **DECLARES_METHOD** -> extension_utils._MergeExtensionFile._attributeTag (Runtime class dictionary)
- extension_utils._MergeExtensionFile - **DECLARES_METHOD** -> extension_utils._MergeExtensionFile.openSection (Runtime class dictionary)
- extension_utils._ResMrgMeta - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- extension_utils - **IMPORTS** -> importlib (Runtime module namespace reference)
- extension_utils.READ_METHOD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- extension_utils.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- extension_utils.ResMgr - **DECLARES_METHOD** -> extension_utils.ResMgr.isInCache (Runtime class dictionary)
- extension_utils.ResMgr - **DECLARES_METHOD** -> extension_utils.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- extension_utils.ResMgr - **DECLARES_METHOD** -> extension_utils.ResMgr.openSection (Runtime class dictionary)
- extension_utils.ResMgr - **DECLARES_METHOD** -> extension_utils.ResMgr.purge (Runtime class dictionary)
- extension_utils.ResMgr - **DECLARES_METHOD** -> extension_utils.ResMgr.addToCache (Runtime class dictionary)
- extension_utils - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- extension_utils.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)