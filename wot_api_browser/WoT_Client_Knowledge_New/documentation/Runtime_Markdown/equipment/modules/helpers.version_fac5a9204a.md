# helpers.version

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.version
- **Objects:** 11
- **Updated:** 2026-12-02 11:18:22

## Objects

### helpers.version

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/version.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ClientVersionMetaModel", 
    "ClientVersionModel", 
    "LOC_VERSION_FILE_PATH", 
    "LocalizationVersionModel", 
    "ResMgr", 
    "VERSION_FILE_PATH", 
    "_clientVersion", 
    "_clientVersionMetaSchema", 
    "_clientVersionSchema", 
    "_locVersion", 
    "_localizationVersionSchema", 
    "absolute_import", 
    "fields", 
    "getClientVersion", 
    "getLocalizationVersion", 
    "models", 
    "schemas", 
    "section2dict", 
    "typing"
  ]
}

### helpers.version.ClientVersionMetaModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_reprArgs", 
    "branch", 
    "buildScriptsRevision", 
    "client", 
    "overrides", 
    "realm"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication

### helpers.version.ClientVersionMetaModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.version.ClientVersionMetaModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication

### helpers.version.ClientVersionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_reprArgs", 
    "appname", 
    "ingameHelpVersion", 
    "meta", 
    "showLicense", 
    "version"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication

### helpers.version.ClientVersionModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.version.ClientVersionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication

### helpers.version.LOC_VERSION_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../loc_version.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages

### helpers.version.LocalizationVersionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_reprArgs", 
    "language", 
    "revision", 
    "version"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Localization and Text

### helpers.version.LocalizationVersionModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.version.LocalizationVersionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Localization and Text

### helpers.version.VERSION_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../version.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages

### helpers.version.getClientVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (force=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.version.getLocalizationVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (force=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

## Relationships

- helpers.version.ClientVersionModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- helpers.version.ClientVersionModel - **DECLARES_METHOD** -> helpers.version.ClientVersionModel._reprArgs (Runtime class dictionary)
- helpers.version - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- helpers.version - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- helpers.version.LocalizationVersionModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- helpers.version.LocalizationVersionModel - **DECLARES_METHOD** -> helpers.version.LocalizationVersionModel._reprArgs (Runtime class dictionary)
- helpers.version - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- helpers.version - **IMPORTS** -> typing (Runtime module namespace reference)
- helpers.version - **IMPORTS** -> section2dict (Runtime module namespace reference)
- helpers.version.ClientVersionMetaModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- helpers.version.ClientVersionMetaModel - **DECLARES_METHOD** -> helpers.version.ClientVersionMetaModel._reprArgs (Runtime class dictionary)
- helpers.version - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)