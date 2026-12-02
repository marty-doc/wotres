# messenger.ext.filters.chain

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.ext.filters.chain
- **Objects:** 21
- **Updated:** 2026-12-02 11:21:44

## Objects

### messenger.ext.filters.chain

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/ext/filters/chain.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "FiltersChain", 
    "IIncomingMessageFilter", 
    "IOutgoingMessageFilter", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "absolute_import", 
    "filter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.FiltersChain

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_FiltersChain__doRemoveInFilter", 
    "_FiltersChain__doRemoveOutFilter", 
    "_FiltersChain__getInFilterByName", 
    "_FiltersChain__prepareInFilters", 
    "_FiltersChain__prepareOutFilters", 
    "addFilter", 
    "chainIn", 
    "chainOut", 
    "hasFilter", 
    "removeFilter", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.FiltersChain._FiltersChain__doRemoveInFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.FiltersChain._FiltersChain__doRemoveOutFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.FiltersChain._FiltersChain__getInFilterByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.FiltersChain._FiltersChain__prepareInFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.FiltersChain._FiltersChain__prepareOutFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.FiltersChain.addFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.FiltersChain.chainIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, senderID, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.FiltersChain.chainOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text, limits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.FiltersChain.hasFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.FiltersChain.removeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.FiltersChain.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contactId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.IIncomingMessageFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.IIncomingMessageFilter.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, senderID, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.chain.IIncomingMessageFilter"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.IOutgoingMessageFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.IOutgoingMessageFilter.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text, limits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.chain.IOutgoingMessageFilter"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.ext.filters.chain.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.ext.filters.chain.filter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ifilter(function or None, sequence) --> ifilter object

Return those items of sequence for which function(item) is true.
If function is None, return the items that are true.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.chain.filter.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.chain.filter"
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.ext.filters.chain.IIncomingMessageFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.ext.filters.chain.IIncomingMessageFilter - **DECLARES_METHOD** -> messenger.ext.filters.chain.IIncomingMessageFilter.filter (Runtime class dictionary)
- messenger.ext.filters.chain.IOutgoingMessageFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.ext.filters.chain.IOutgoingMessageFilter - **DECLARES_METHOD** -> messenger.ext.filters.chain.IOutgoingMessageFilter.filter (Runtime class dictionary)
- messenger.ext.filters.chain.filter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.ext.filters.chain.filter - **DECLARES_METHOD** -> messenger.ext.filters.chain.filter.next (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.ext.filters.chain.FiltersChain - **DECLARES_METHOD** -> messenger.ext.filters.chain.FiltersChain.reset (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain - **DECLARES_METHOD** -> messenger.ext.filters.chain.FiltersChain._FiltersChain__getInFilterByName (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain - **DECLARES_METHOD** -> messenger.ext.filters.chain.FiltersChain.addFilter (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain - **DECLARES_METHOD** -> messenger.ext.filters.chain.FiltersChain.hasFilter (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain - **DECLARES_METHOD** -> messenger.ext.filters.chain.FiltersChain.chainIn (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain - **DECLARES_METHOD** -> messenger.ext.filters.chain.FiltersChain._FiltersChain__doRemoveOutFilter (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain - **DECLARES_METHOD** -> messenger.ext.filters.chain.FiltersChain.removeFilter (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain - **DECLARES_METHOD** -> messenger.ext.filters.chain.FiltersChain.chainOut (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain - **DECLARES_METHOD** -> messenger.ext.filters.chain.FiltersChain._FiltersChain__doRemoveInFilter (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain - **DECLARES_METHOD** -> messenger.ext.filters.chain.FiltersChain._FiltersChain__prepareOutFilters (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain - **DECLARES_METHOD** -> messenger.ext.filters.chain.FiltersChain._FiltersChain__prepareInFilters (Runtime class dictionary)