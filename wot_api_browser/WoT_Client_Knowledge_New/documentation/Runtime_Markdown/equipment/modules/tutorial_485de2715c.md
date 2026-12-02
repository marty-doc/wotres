# tutorial

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial
- **Objects:** 14
- **Updated:** 2026-12-02 11:23:06

## Objects

### tutorial

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ITutorialLoader", 
    "absolute_import", 
    "cache", 
    "control", 
    "core", 
    "data", 
    "doc_loader", 
    "getTutorialConfig", 
    "gui", 
    "hints_manager", 
    "loader", 
    "logger", 
    "settings"
  ]
}

### tutorial.ITutorialLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "gui", 
    "hintsManager", 
    "init", 
    "isRunning", 
    "isTutorialStopped", 
    "refuse", 
    "run", 
    "stop", 
    "tutorial", 
    "tutorialID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills

### tutorial.ITutorialLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.ITutorialLoader.gui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### tutorial.ITutorialLoader.hintsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.ITutorialLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.ITutorialLoader.isRunning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.ITutorialLoader.isTutorialStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.ITutorialLoader.refuse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.ITutorialLoader.run

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.ITutorialLoader.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.ITutorialLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.ITutorialLoader.tutorialID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.getTutorialConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

## Relationships

- tutorial - **IMPORTS** -> tutorial.control (Runtime module namespace reference)
- tutorial - **IMPORTS** -> tutorial.doc_loader (Runtime module namespace reference)
- tutorial - **IMPORTS** -> tutorial.settings (Runtime module namespace reference)
- tutorial - **IMPORTS** -> tutorial.hints_manager (Runtime module namespace reference)
- tutorial - **IMPORTS** -> tutorial.cache (Runtime module namespace reference)
- tutorial - **IMPORTS** -> tutorial.loader (Runtime module namespace reference)
- tutorial - **IMPORTS** -> tutorial.core (Runtime module namespace reference)
- tutorial.ITutorialLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.ITutorialLoader - **DECLARES_METHOD** -> tutorial.ITutorialLoader.refuse (Runtime class dictionary)
- tutorial.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.ITutorialLoader.isRunning (Runtime property descriptor)
- tutorial.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.ITutorialLoader.gui (Runtime property descriptor)
- tutorial.ITutorialLoader - **DECLARES_METHOD** -> tutorial.ITutorialLoader.stop (Runtime class dictionary)
- tutorial.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.ITutorialLoader.tutorialID (Runtime property descriptor)
- tutorial.ITutorialLoader - **DECLARES_METHOD** -> tutorial.ITutorialLoader.fini (Runtime class dictionary)
- tutorial.ITutorialLoader - **DECLARES_METHOD** -> tutorial.ITutorialLoader.init (Runtime class dictionary)
- tutorial.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.ITutorialLoader.hintsManager (Runtime property descriptor)
- tutorial.ITutorialLoader - **DECLARES_METHOD** -> tutorial.ITutorialLoader.run (Runtime class dictionary)
- tutorial.ITutorialLoader - **DECLARES_METHOD** -> tutorial.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- tutorial.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.ITutorialLoader.tutorial (Runtime property descriptor)
- tutorial - **IMPORTS** -> tutorial.gui (Runtime module namespace reference)
- tutorial - **IMPORTS** -> tutorial.logger (Runtime module namespace reference)
- tutorial - **IMPORTS** -> tutorial.data (Runtime module namespace reference)