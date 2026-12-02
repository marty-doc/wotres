# skeletons.festivity_factory

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.festivity_factory
- **Objects:** 5
- **Updated:** 2026-12-02 11:22:45

## Objects

### skeletons.festivity_factory

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/festivity_factory.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IFestivityFactory"
  ]
}

**Additional Topics:** Equipment and Consumables

### skeletons.festivity_factory.IFestivityFactory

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

**Additional Topics:** Equipment and Consumables

### skeletons.festivity_factory.IFestivityFactory.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.festivity_factory.IFestivityFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### skeletons.festivity_factory.IFestivityFactory.getProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.festivity_factory.IFestivityFactory"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### skeletons.festivity_factory.IFestivityFactory.getRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.festivity_factory.IFestivityFactory"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

## Relationships

- skeletons.festivity_factory.IFestivityFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.festivity_factory.IFestivityFactory - **DECLARES_METHOD** -> skeletons.festivity_factory.IFestivityFactory.getProcessor (Runtime class dictionary)
- skeletons.festivity_factory.IFestivityFactory - **DECLARES_METHOD** -> skeletons.festivity_factory.IFestivityFactory.getController (Runtime class dictionary)
- skeletons.festivity_factory.IFestivityFactory - **DECLARES_METHOD** -> skeletons.festivity_factory.IFestivityFactory.getRequester (Runtime class dictionary)