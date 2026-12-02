# festivity.dummy.df_processor

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/festivity.dummy.df_processor
- **Objects:** 5
- **Updated:** 2026-12-02 10:58:57

## Objects

### festivity.dummy.df_processor

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/festivity/dummy/df_processor.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseFestivityProcessor", 
    "DummyCommandsProcessor", 
    "absolute_import"
  ]
}

**Additional Topics:** Platform and System Integration

### festivity.dummy.df_processor.BaseFestivityProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_perform", 
    "setCommandProxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### festivity.dummy.df_processor.BaseFestivityProcessor._perform

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.dummy.df_processor.BaseFestivityProcessor"
}

**Additional Topics:** Platform and System Integration

### festivity.dummy.df_processor.BaseFestivityProcessor.setCommandProxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.dummy.df_processor.BaseFestivityProcessor"
}

**Additional Topics:** Platform and System Integration

### festivity.dummy.df_processor.DummyCommandsProcessor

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

## Relationships

- festivity.dummy.df_processor.DummyCommandsProcessor - **INHERITS** -> festivity.base.BaseFestivityProcessor (Runtime class __bases__)
- festivity.dummy.df_processor.BaseFestivityProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- festivity.dummy.df_processor.BaseFestivityProcessor - **DECLARES_METHOD** -> festivity.dummy.df_processor.BaseFestivityProcessor._perform (Runtime class dictionary)
- festivity.dummy.df_processor.BaseFestivityProcessor - **DECLARES_METHOD** -> festivity.dummy.df_processor.BaseFestivityProcessor.setCommandProxy (Runtime class dictionary)