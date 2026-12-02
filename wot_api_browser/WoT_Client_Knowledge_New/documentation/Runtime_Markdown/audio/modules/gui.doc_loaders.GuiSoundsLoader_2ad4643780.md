# gui.doc_loaders.GuiSoundsLoader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/gui.doc_loaders.GuiSoundsLoader
- **Objects:** 10
- **Updated:** 2026-12-02 11:04:57

## Objects

### gui.doc_loaders.GuiSoundsLoader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/doc_loaders/GuiSoundsLoader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "DEFAULT_GUI_SOUND_BANK", 
    "GuiSoundsLoader", 
    "LOG_WARNING", 
    "ResMgr", 
    "UNKNOWN_SOUND_BANK", 
    "WWISE", 
    "_xml", 
    "absolute_import", 
    "doc_loaders", 
    "typing"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.GuiSoundsLoader.DEFAULT_GUI_SOUND_BANK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui.bnk

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CONTROLS", 
    "CONTROLS_DEFAULT", 
    "CONTROLS_OVERRIDES", 
    "CONTROLS_SCHEMAS", 
    "EFFECTS", 
    "SCHEMA_GROUPS", 
    "SCHEMA_SOUNDS", 
    "XML_PATH", 
    "_GuiSoundsLoader__readControlsSounds", 
    "_GuiSoundsLoader__readEffectsSounds", 
    "getControlSound", 
    "getEffectSound", 
    "load"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader._GuiSoundsLoader__readControlsSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader._GuiSoundsLoader__readEffectsSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables, User Interface

### gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader.getControlSound

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader.getEffectSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables, User Interface

### gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.GuiSoundsLoader.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.doc_loaders.GuiSoundsLoader.UNKNOWN_SOUND_BANK

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

## Relationships

- gui.doc_loaders.GuiSoundsLoader - **IMPORTS** -> gui.doc_loaders (Runtime module namespace reference)
- gui.doc_loaders.GuiSoundsLoader - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader.load (Runtime class dictionary)
- gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader._GuiSoundsLoader__readEffectsSounds (Runtime class dictionary)
- gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader._GuiSoundsLoader__readControlsSounds (Runtime class dictionary)
- gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader.getEffectSound (Runtime class dictionary)
- gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader - **DECLARES_METHOD** -> gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader.getControlSound (Runtime class dictionary)
- gui.doc_loaders.GuiSoundsLoader - **IMPORTS** -> items._xml (Runtime module namespace reference)
- gui.doc_loaders.GuiSoundsLoader - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.doc_loaders.GuiSoundsLoader - **IMPORTS** -> typing (Runtime module namespace reference)