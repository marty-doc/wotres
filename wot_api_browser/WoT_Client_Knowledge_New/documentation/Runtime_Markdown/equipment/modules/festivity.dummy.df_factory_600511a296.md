# festivity.dummy.df_factory

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/festivity.dummy.df_factory
- **Objects:** 13
- **Updated:** 2026-12-02 10:58:57

## Objects

### festivity.dummy.df_factory

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/festivity/dummy/df_factory.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "DummyCommandsProcessor", 
    "DummyController", 
    "DummyFactory", 
    "DummyRequester", 
    "IFestivityFactory", 
    "absolute_import"
  ]
}

### festivity.dummy.df_factory.DummyCommandsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "festivity.base.BaseFestivityProcessor"
  ]
}

**Additional Topics:** Platform and System Integration

### festivity.dummy.df_factory.DummyController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isEnabled"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Entities and Components

### festivity.dummy.df_factory.DummyController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.dummy.df_factory.DummyController"
}

**Additional Topics:** Entities and Components

### festivity.dummy.df_factory.DummyFactory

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

### festivity.dummy.df_factory.DummyFactory.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.dummy.df_factory.DummyFactory"
}

**Additional Topics:** Entities and Components

### festivity.dummy.df_factory.DummyFactory.getProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.dummy.df_factory.DummyFactory"
}

**Additional Topics:** Platform and System Integration

### festivity.dummy.df_factory.DummyFactory.getRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.dummy.df_factory.DummyFactory"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### festivity.dummy.df_factory.DummyRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "dataKey"
  ], 
  "bases": [
    "festivity.base.BaseFestivityRequester"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### festivity.dummy.df_factory.IFestivityFactory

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

### festivity.dummy.df_factory.IFestivityFactory.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.dummy.df_factory.IFestivityFactory"
}

**Additional Topics:** Entities and Components

### festivity.dummy.df_factory.IFestivityFactory.getProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.dummy.df_factory.IFestivityFactory"
}

**Additional Topics:** Platform and System Integration

### festivity.dummy.df_factory.IFestivityFactory.getRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.dummy.df_factory.IFestivityFactory"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

## Relationships

- festivity.dummy.df_factory.DummyFactory - **INHERITS** -> skeletons.festivity_factory.IFestivityFactory (Runtime class __bases__)
- festivity.dummy.df_factory.DummyFactory - **DECLARES_METHOD** -> festivity.dummy.df_factory.DummyFactory.getProcessor (Runtime class dictionary)
- festivity.dummy.df_factory.DummyFactory - **DECLARES_METHOD** -> festivity.dummy.df_factory.DummyFactory.getRequester (Runtime class dictionary)
- festivity.dummy.df_factory.DummyFactory - **DECLARES_METHOD** -> festivity.dummy.df_factory.DummyFactory.getController (Runtime class dictionary)
- festivity.dummy.df_factory.DummyCommandsProcessor - **INHERITS** -> festivity.base.BaseFestivityProcessor (Runtime class __bases__)
- festivity.dummy.df_factory.IFestivityFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- festivity.dummy.df_factory.IFestivityFactory - **DECLARES_METHOD** -> festivity.dummy.df_factory.IFestivityFactory.getProcessor (Runtime class dictionary)
- festivity.dummy.df_factory.IFestivityFactory - **DECLARES_METHOD** -> festivity.dummy.df_factory.IFestivityFactory.getController (Runtime class dictionary)
- festivity.dummy.df_factory.IFestivityFactory - **DECLARES_METHOD** -> festivity.dummy.df_factory.IFestivityFactory.getRequester (Runtime class dictionary)
- festivity.dummy.df_factory.DummyController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- festivity.dummy.df_factory.DummyController - **DECLARES_METHOD** -> festivity.dummy.df_factory.DummyController.isEnabled (Runtime class dictionary)
- festivity.dummy.df_factory.DummyRequester - **INHERITS** -> festivity.base.BaseFestivityRequester (Runtime class __bases__)