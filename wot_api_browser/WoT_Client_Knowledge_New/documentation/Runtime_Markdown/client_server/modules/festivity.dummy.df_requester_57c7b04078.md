# festivity.dummy.df_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/festivity.dummy.df_requester
- **Objects:** 5
- **Updated:** 2026-12-02 10:58:57

## Objects

### festivity.dummy.df_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/festivity/dummy/df_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseFestivityRequester", 
    "DummyRequester", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### festivity.dummy.df_requester.BaseFestivityRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "dataKey"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### festivity.dummy.df_requester.BaseFestivityRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.dummy.df_requester.BaseFestivityRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### festivity.dummy.df_requester.BaseFestivityRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.dummy.df_requester.BaseFestivityRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### festivity.dummy.df_requester.DummyRequester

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

## Relationships

- festivity.dummy.df_requester.DummyRequester - **INHERITS** -> festivity.base.BaseFestivityRequester (Runtime class __bases__)
- festivity.dummy.df_requester.BaseFestivityRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- festivity.dummy.df_requester.BaseFestivityRequester - **DECLARES_METHOD** -> festivity.dummy.df_requester.BaseFestivityRequester._requestCache (Runtime class dictionary)
- festivity.dummy.df_requester.BaseFestivityRequester - **DECLARES_METHOD** -> festivity.dummy.df_requester.BaseFestivityRequester._preprocessValidData (Runtime class dictionary)