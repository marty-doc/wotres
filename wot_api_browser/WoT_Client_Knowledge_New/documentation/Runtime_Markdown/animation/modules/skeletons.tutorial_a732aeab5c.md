# skeletons.tutorial

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.tutorial
- **Objects:** 31
- **Updated:** 2026-12-02 11:22:49

## Objects

### skeletons.tutorial

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/tutorial.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IGuiController", 
    "ITutorialLoader", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### skeletons.tutorial.IGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "clear", 
    "clearTriggers", 
    "closeInteractiveHint", 
    "fini", 
    "getFoundComponentsIDs", 
    "getViewTutorialID", 
    "init", 
    "playComponentAnimation", 
    "setComponentProps", 
    "setCriteria", 
    "setHintsWithClientTriggers", 
    "setTriggers", 
    "setViewCriteria", 
    "setup", 
    "setupViewContextHints", 
    "showInteractiveHint", 
    "stopComponentAnimation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### skeletons.tutorial.IGuiController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.IGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### skeletons.tutorial.IGuiController.clearTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.IGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### skeletons.tutorial.IGuiController.closeInteractiveHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.IGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### skeletons.tutorial.IGuiController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.IGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### skeletons.tutorial.IGuiController.getFoundComponentsIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.IGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.tutorial.IGuiController.getViewTutorialID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.IGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.tutorial.IGuiController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProviders)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.IGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### skeletons.tutorial.IGuiController.playComponentAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, animType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.IGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.tutorial.IGuiController.setComponentProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, props)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.IGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.tutorial.IGuiController.setCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.IGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### skeletons.tutorial.IGuiController.setHintsWithClientTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientTriggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.IGuiController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### skeletons.tutorial.IGuiController.setTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, triggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.IGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### skeletons.tutorial.IGuiController.setViewCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, viewUniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.IGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.tutorial.IGuiController.setup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.IGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### skeletons.tutorial.IGuiController.setupViewContextHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.IGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### skeletons.tutorial.IGuiController.showInteractiveHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.IGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### skeletons.tutorial.IGuiController.stopComponentAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, animType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.IGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.tutorial.ITutorialLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### skeletons.tutorial.ITutorialLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### skeletons.tutorial.ITutorialLoader.gui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.tutorial.ITutorialLoader.hintsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### skeletons.tutorial.ITutorialLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### skeletons.tutorial.ITutorialLoader.isRunning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### skeletons.tutorial.ITutorialLoader.isTutorialStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### skeletons.tutorial.ITutorialLoader.refuse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### skeletons.tutorial.ITutorialLoader.run

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### skeletons.tutorial.ITutorialLoader.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### skeletons.tutorial.ITutorialLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### skeletons.tutorial.ITutorialLoader.tutorialID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

## Relationships

- skeletons.tutorial.ITutorialLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.tutorial.ITutorialLoader - **DECLARES_METHOD** -> skeletons.tutorial.ITutorialLoader.refuse (Runtime class dictionary)
- skeletons.tutorial.ITutorialLoader - **DECLARES_PROPERTY** -> skeletons.tutorial.ITutorialLoader.isRunning (Runtime property descriptor)
- skeletons.tutorial.ITutorialLoader - **DECLARES_PROPERTY** -> skeletons.tutorial.ITutorialLoader.gui (Runtime property descriptor)
- skeletons.tutorial.ITutorialLoader - **DECLARES_METHOD** -> skeletons.tutorial.ITutorialLoader.stop (Runtime class dictionary)
- skeletons.tutorial.ITutorialLoader - **DECLARES_PROPERTY** -> skeletons.tutorial.ITutorialLoader.tutorialID (Runtime property descriptor)
- skeletons.tutorial.ITutorialLoader - **DECLARES_METHOD** -> skeletons.tutorial.ITutorialLoader.fini (Runtime class dictionary)
- skeletons.tutorial.ITutorialLoader - **DECLARES_METHOD** -> skeletons.tutorial.ITutorialLoader.init (Runtime class dictionary)
- skeletons.tutorial.ITutorialLoader - **DECLARES_PROPERTY** -> skeletons.tutorial.ITutorialLoader.hintsManager (Runtime property descriptor)
- skeletons.tutorial.ITutorialLoader - **DECLARES_METHOD** -> skeletons.tutorial.ITutorialLoader.run (Runtime class dictionary)
- skeletons.tutorial.ITutorialLoader - **DECLARES_METHOD** -> skeletons.tutorial.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- skeletons.tutorial.ITutorialLoader - **DECLARES_PROPERTY** -> skeletons.tutorial.ITutorialLoader.tutorial (Runtime property descriptor)
- skeletons.tutorial.IGuiController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.tutorial.IGuiController - **DECLARES_METHOD** -> skeletons.tutorial.IGuiController.setComponentProps (Runtime class dictionary)
- skeletons.tutorial.IGuiController - **DECLARES_METHOD** -> skeletons.tutorial.IGuiController.setTriggers (Runtime class dictionary)
- skeletons.tutorial.IGuiController - **DECLARES_METHOD** -> skeletons.tutorial.IGuiController.setViewCriteria (Runtime class dictionary)
- skeletons.tutorial.IGuiController - **DECLARES_METHOD** -> skeletons.tutorial.IGuiController.closeInteractiveHint (Runtime class dictionary)
- skeletons.tutorial.IGuiController - **DECLARES_METHOD** -> skeletons.tutorial.IGuiController.fini (Runtime class dictionary)
- skeletons.tutorial.IGuiController - **DECLARES_METHOD** -> skeletons.tutorial.IGuiController.showInteractiveHint (Runtime class dictionary)
- skeletons.tutorial.IGuiController - **DECLARES_METHOD** -> skeletons.tutorial.IGuiController.setCriteria (Runtime class dictionary)
- skeletons.tutorial.IGuiController - **DECLARES_METHOD** -> skeletons.tutorial.IGuiController.playComponentAnimation (Runtime class dictionary)
- skeletons.tutorial.IGuiController - **DECLARES_METHOD** -> skeletons.tutorial.IGuiController.setupViewContextHints (Runtime class dictionary)
- skeletons.tutorial.IGuiController - **DECLARES_METHOD** -> skeletons.tutorial.IGuiController.getFoundComponentsIDs (Runtime class dictionary)
- skeletons.tutorial.IGuiController - **DECLARES_METHOD** -> skeletons.tutorial.IGuiController.stopComponentAnimation (Runtime class dictionary)
- skeletons.tutorial.IGuiController - **DECLARES_METHOD** -> skeletons.tutorial.IGuiController.clearTriggers (Runtime class dictionary)
- skeletons.tutorial.IGuiController - **DECLARES_METHOD** -> skeletons.tutorial.IGuiController.getViewTutorialID (Runtime class dictionary)
- skeletons.tutorial.IGuiController - **DECLARES_METHOD** -> skeletons.tutorial.IGuiController.setup (Runtime class dictionary)
- skeletons.tutorial.IGuiController - **DECLARES_METHOD** -> skeletons.tutorial.IGuiController.init (Runtime class dictionary)
- skeletons.tutorial.IGuiController - **DECLARES_METHOD** -> skeletons.tutorial.IGuiController.setHintsWithClientTriggers (Runtime class dictionary)
- skeletons.tutorial.IGuiController - **DECLARES_METHOD** -> skeletons.tutorial.IGuiController.clear (Runtime class dictionary)
- skeletons.tutorial - **IMPORTS** -> typing (Runtime module namespace reference)