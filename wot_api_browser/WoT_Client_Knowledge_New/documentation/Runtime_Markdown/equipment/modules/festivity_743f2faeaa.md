# festivity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/festivity
- **Objects:** 10
- **Updated:** 2026-12-02 10:58:57

## Objects

### festivity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/festivity/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DummyFactory", 
    "IFestivityFactory", 
    "absolute_import", 
    "base", 
    "dummy", 
    "getFestivityConfig"
  ]
}

### festivity.DummyFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getController", 
    "getProcessor", 
    "getRequester"
  ], 
  "bases": [
    "skeletons.festivity_factory.IFestivityFactory"
  ]
}

### festivity.DummyFactory.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.DummyFactory"
}

**Additional Topics:** Entities and Components

### festivity.DummyFactory.getProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.DummyFactory"
}

**Additional Topics:** Platform and System Integration

### festivity.DummyFactory.getRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.DummyFactory"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### festivity.IFestivityFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getController", 
    "getProcessor", 
    "getRequester"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### festivity.IFestivityFactory.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.IFestivityFactory"
}

**Additional Topics:** Entities and Components

### festivity.IFestivityFactory.getProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.IFestivityFactory"
}

**Additional Topics:** Platform and System Integration

### festivity.IFestivityFactory.getRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.IFestivityFactory"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### festivity.getFestivityConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

## Relationships

- festivity - **IMPORTS** -> festivity.dummy (Runtime module namespace reference)
- festivity.DummyFactory - **INHERITS** -> skeletons.festivity_factory.IFestivityFactory (Runtime class __bases__)
- festivity.DummyFactory - **DECLARES_METHOD** -> festivity.DummyFactory.getProcessor (Runtime class dictionary)
- festivity.DummyFactory - **DECLARES_METHOD** -> festivity.DummyFactory.getRequester (Runtime class dictionary)
- festivity.DummyFactory - **DECLARES_METHOD** -> festivity.DummyFactory.getController (Runtime class dictionary)
- festivity - **IMPORTS** -> festivity.base (Runtime module namespace reference)
- festivity.IFestivityFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- festivity.IFestivityFactory - **DECLARES_METHOD** -> festivity.IFestivityFactory.getProcessor (Runtime class dictionary)
- festivity.IFestivityFactory - **DECLARES_METHOD** -> festivity.IFestivityFactory.getController (Runtime class dictionary)
- festivity.IFestivityFactory - **DECLARES_METHOD** -> festivity.IFestivityFactory.getRequester (Runtime class dictionary)