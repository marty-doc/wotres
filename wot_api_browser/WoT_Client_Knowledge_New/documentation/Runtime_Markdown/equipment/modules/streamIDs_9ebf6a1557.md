# streamIDs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/streamIDs
- **Objects:** 15
- **Updated:** 2026-12-02 11:23:05

## Objects

### streamIDs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/streamIDs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CHAT_INITIALIZATION_ID", 
    "RangeStreamIDCallbacks", 
    "STREAM_ID_ACCOUNT_CMDS_MAX", 
    "STREAM_ID_ACCOUNT_CMDS_MIN", 
    "STREAM_ID_AVATAR_BATTLE_RESULTS", 
    "STREAM_ID_AVATAR_EMPTY_BATTLE_RESULTS", 
    "STREAM_ID_CHAT_MAX", 
    "STREAM_ID_CHAT_MIN", 
    "absolute_import", 
    "print_function", 
    "xrange"
  ]
}

### streamIDs.CHAT_INITIALIZATION_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### streamIDs.RangeStreamIDCallbacks

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_RangeStreamIDCallbacks__getKeySequence", 
    "addRangeCallback", 
    "clear", 
    "delRangeCallback", 
    "getCallbackForStreamID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### streamIDs.RangeStreamIDCallbacks._RangeStreamIDCallbacks__getKeySequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, range)

**Attributes and Metadata (JSON):**

{
  "owner_class": "streamIDs.RangeStreamIDCallbacks"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### streamIDs.RangeStreamIDCallbacks.addRangeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, range, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "streamIDs.RangeStreamIDCallbacks"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### streamIDs.RangeStreamIDCallbacks.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "streamIDs.RangeStreamIDCallbacks"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### streamIDs.RangeStreamIDCallbacks.delRangeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, range)

**Attributes and Metadata (JSON):**

{
  "owner_class": "streamIDs.RangeStreamIDCallbacks"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### streamIDs.RangeStreamIDCallbacks.getCallbackForStreamID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, streamID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "streamIDs.RangeStreamIDCallbacks"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### streamIDs.STREAM_ID_ACCOUNT_CMDS_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### streamIDs.STREAM_ID_ACCOUNT_CMDS_MIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

200

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### streamIDs.STREAM_ID_AVATAR_BATTLE_RESULTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Entities and Components

### streamIDs.STREAM_ID_AVATAR_EMPTY_BATTLE_RESULTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

101

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Entities and Components

### streamIDs.STREAM_ID_CHAT_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

99

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### streamIDs.STREAM_ID_CHAT_MIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### streamIDs.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- streamIDs.RangeStreamIDCallbacks - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- streamIDs.RangeStreamIDCallbacks - **DECLARES_METHOD** -> streamIDs.RangeStreamIDCallbacks.addRangeCallback (Runtime class dictionary)
- streamIDs.RangeStreamIDCallbacks - **DECLARES_METHOD** -> streamIDs.RangeStreamIDCallbacks.delRangeCallback (Runtime class dictionary)
- streamIDs.RangeStreamIDCallbacks - **DECLARES_METHOD** -> streamIDs.RangeStreamIDCallbacks._RangeStreamIDCallbacks__getKeySequence (Runtime class dictionary)
- streamIDs.RangeStreamIDCallbacks - **DECLARES_METHOD** -> streamIDs.RangeStreamIDCallbacks.clear (Runtime class dictionary)
- streamIDs.RangeStreamIDCallbacks - **DECLARES_METHOD** -> streamIDs.RangeStreamIDCallbacks.getCallbackForStreamID (Runtime class dictionary)
- streamIDs.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)