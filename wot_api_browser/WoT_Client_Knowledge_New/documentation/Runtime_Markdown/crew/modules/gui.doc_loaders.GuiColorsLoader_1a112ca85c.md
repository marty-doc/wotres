# gui.doc_loaders.GuiColorsLoader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.doc_loaders.GuiColorsLoader
- **Objects:** 27
- **Updated:** 2026-12-02 11:04:57

## Objects

### gui.doc_loaders.GuiColorsLoader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/doc_loaders/GuiColorsLoader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "COLOR_BLIND_SUB_SCHEME", 
    "DEFAULT_SUB_SCHEME", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "Math", 
    "ResMgr", 
    "_GuiColorsLoader", 
    "_g_instance", 
    "_xml", 
    "absolute_import", 
    "listitems", 
    "load"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader.COLOR_BLIND_SUB_SCHEME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

color_blind

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader.DEFAULT_SUB_SCHEME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

default

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.doc_loaders.GuiColorsLoader.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "ADJUST", 
    "ALIAS", 
    "COLOR_BLIND_TAG", 
    "DEFAULTS", 
    "DEFAULT_ADJUST_OFFSET", 
    "DEFAULT_ALIAS_COLOR", 
    "DEFAULT_COLOR_OFFSET", 
    "DEFAULT_RGBA_COLOR", 
    "DEFAULT_SCHEME", 
    "DEFAULT_TAG", 
    "DEFAULT_TRANSFORM_COLOR_MULT", 
    "DEFAULT_TRANSFORM_COLOR_OFFSET", 
    "GROUP", 
    "MULT", 
    "OFFSET", 
    "RGBA", 
    "STRING_NAMES", 
    "TRANSFORM", 
    "VECTOR4_NAMES", 
    "XML_PATH", 
    "_GuiColorsLoader__initColorScheme", 
    "_GuiColorsLoader__overrideTags", 
    "_GuiColorsLoader__readColorScheme", 
    "_GuiColorsLoader__readColorSection", 
    "_GuiColorsLoader__readFilters", 
    "_GuiColorsLoader__readHash", 
    "_GuiColorsLoader__readString", 
    "_GuiColorsLoader__readTransformSection", 
    "_GuiColorsLoader__readVector4", 
    "_GuiColorsLoader__readXML", 
    "clear", 
    "getColorScheme", 
    "getSubScheme", 
    "getSubSchemeToFlash", 
    "items", 
    "load", 
    "schemasNames"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__initColorScheme

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__overrideTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootSection, baseHash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readColorScheme

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hashh)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readColorSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, color_scheme)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readHash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, tagName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readTransformSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readVector4

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, tagName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readXML

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.getColorScheme

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schemeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.getSubScheme

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schemeName, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.getSubSchemeToFlash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schemeName, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.schemasNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader._g_instance

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiColorsLoader__colors", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiColorsLoader.load

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.load (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.schemasNames (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readString (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.getSubSchemeToFlash (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__initColorScheme (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readXML (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.getColorScheme (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readHash (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readVector4 (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readTransformSection (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readFilters (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.items (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.clear (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__overrideTags (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readColorSection (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.getSubScheme (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readColorScheme (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader - **EXPOSES_RUNTIME_INSTANCE** -> gui.doc_loaders.GuiColorsLoader._GuiColorsLoader (Instance found in module global namespace)
- gui.doc_loaders.GuiColorsLoader - **IMPORTS** -> items._xml (Runtime module namespace reference)
- gui.doc_loaders.GuiColorsLoader - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.doc_loaders.GuiColorsLoader - **IMPORTS** -> Math (Runtime module namespace reference)