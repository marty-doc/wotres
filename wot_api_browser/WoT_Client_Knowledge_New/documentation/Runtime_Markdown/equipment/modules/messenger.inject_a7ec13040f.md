# messenger.inject

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.inject
- **Objects:** 3
- **Updated:** 2026-12-02 11:21:53

## Objects

### messenger.inject

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/inject.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "MessengerEntry", 
    "absolute_import", 
    "channelsCtrlProperty", 
    "messengerEntryProperty"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.inject.channelsCtrlProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.inject.messengerEntryProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.inject.channelsCtrlProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- messenger.inject.messengerEntryProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- messenger.inject - **IMPORTS** -> messenger.MessengerEntry (Runtime module namespace reference)