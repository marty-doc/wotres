# GlobalMapBase

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GlobalMapBase
- **Objects:** 31
- **Updated:** 2026-12-02 10:56:51

## Objects

### GlobalMapBase

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/GlobalMapBase.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "GM_CLIENT_METHOD", 
    "GM_ERROR", 
    "GM_ERROR_NAMES", 
    "GM_OP", 
    "GlobalMapBase", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG_DEV", 
    "OK", 
    "OpsUnpacker", 
    "absolute_import", 
    "initOpsFormatDef", 
    "packPascalString", 
    "pickle", 
    "struct", 
    "unpackPascalString", 
    "viewitems", 
    "xrange"
  ]
}

### GlobalMapBase.GM_CLIENT_METHOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "JOIN_BATTLE", 
    "KEEP_ALIVE", 
    "SET_DEV_MODE", 
    "SUBSCRIBE", 
    "UNSUBSCRIBE"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication

### GlobalMapBase.GM_ERROR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BAD_METHOD", 
    "BATTLE_NOT_FOUND", 
    "METHOD_COOLDOWN", 
    "NO_CLAN", 
    "OK", 
    "UNIT_NOT_READY", 
    "WAIT_OK"
  ], 
  "bases": []
}

### GlobalMapBase.GM_OP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FINISH_BATTLE", 
    "ON_CLAN_RESTORED", 
    "REMOVE_BATTLE", 
    "REMOVE_BATTLE_UNIT", 
    "UNPACK_BATTLE", 
    "UNPACK_BATTLE_UNIT"
  ], 
  "bases": []
}

### GlobalMapBase.GlobalMapBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "FORMAT_ADD_BATTLE_HEADER", 
    "FORMAT_ADD_BATTLE_UNIT_HEADER", 
    "FORMAT_HEADER", 
    "SIZE_ADD_BATTLE_HEADER", 
    "SIZE_ADD_BATTLE_UNIT_HEADER", 
    "SIZE_HEADER", 
    "_addBattle", 
    "_addBattleUnit", 
    "_empty", 
    "_finishBattle", 
    "_opsFormatDefs", 
    "_persist", 
    "_removeBattle", 
    "_removeBattleUnit", 
    "_unpackBattle", 
    "_unpackBattleUnit", 
    "deserialize", 
    "pack", 
    "serialize", 
    "unpack"
  ], 
  "bases": [
    "ops_pack.OpsUnpacker"
  ]
}

### GlobalMapBase.GlobalMapBase._addBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleID, peripheryID, createTime, startTime, localizedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

**Additional Topics:** Battle Logic

### GlobalMapBase.GlobalMapBase._addBattleUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleID, strUnitUpdate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

**Additional Topics:** Battle Logic

### GlobalMapBase.GlobalMapBase._empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.GlobalMapBase._finishBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

**Additional Topics:** Battle Logic

### GlobalMapBase.GlobalMapBase._persist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.GlobalMapBase._removeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

**Additional Topics:** Battle Logic

### GlobalMapBase.GlobalMapBase._removeBattleUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

**Additional Topics:** Battle Logic

### GlobalMapBase.GlobalMapBase._unpackBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

**Additional Topics:** Battle Logic

### GlobalMapBase.GlobalMapBase._unpackBattleUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

**Additional Topics:** Battle Logic

### GlobalMapBase.GlobalMapBase.deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pdata)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.GlobalMapBase.pack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.GlobalMapBase.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.GlobalMapBase.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GlobalMapBase.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GlobalMapBase.OK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### GlobalMapBase.OpsUnpacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_appendOp", 
    "_onUnpackedOp", 
    "storeOp", 
    "unpackOps"
  ], 
  "bases": []
}

### GlobalMapBase.OpsUnpacker._appendOp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, op, packedArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GlobalMapBase.OpsUnpacker"
}

### GlobalMapBase.OpsUnpacker._onUnpackedOp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, opCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GlobalMapBase.OpsUnpacker"
}

### GlobalMapBase.OpsUnpacker.storeOp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, op, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GlobalMapBase.OpsUnpacker"
}

**Additional Topics:** Store and Purchases

### GlobalMapBase.OpsUnpacker.unpackOps

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GlobalMapBase.OpsUnpacker"
}

### GlobalMapBase.initOpsFormatDef

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (opsFormatDefs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### GlobalMapBase.packPascalString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### GlobalMapBase.unpackPascalString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### GlobalMapBase.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### GlobalMapBase.xrange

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

- GlobalMapBase - **IMPORTS** -> struct (Runtime module namespace reference)
- GlobalMapBase.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GlobalMapBase.GlobalMapBase - **INHERITS** -> ops_pack.OpsUnpacker (Runtime class __bases__)
- GlobalMapBase.GlobalMapBase - **DECLARES_METHOD** -> GlobalMapBase.GlobalMapBase._persist (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase - **DECLARES_METHOD** -> GlobalMapBase.GlobalMapBase._unpackBattle (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase - **DECLARES_METHOD** -> GlobalMapBase.GlobalMapBase._empty (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase - **DECLARES_METHOD** -> GlobalMapBase.GlobalMapBase._removeBattle (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase - **DECLARES_METHOD** -> GlobalMapBase.GlobalMapBase.unpack (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase - **DECLARES_METHOD** -> GlobalMapBase.GlobalMapBase.serialize (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase - **DECLARES_METHOD** -> GlobalMapBase.GlobalMapBase.deserialize (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase - **DECLARES_METHOD** -> GlobalMapBase.GlobalMapBase._finishBattle (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase - **DECLARES_METHOD** -> GlobalMapBase.GlobalMapBase._addBattleUnit (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase - **DECLARES_METHOD** -> GlobalMapBase.GlobalMapBase._removeBattleUnit (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase - **DECLARES_METHOD** -> GlobalMapBase.GlobalMapBase._unpackBattleUnit (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase - **DECLARES_METHOD** -> GlobalMapBase.GlobalMapBase._addBattle (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase - **DECLARES_METHOD** -> GlobalMapBase.GlobalMapBase.pack (Runtime class dictionary)
- GlobalMapBase.OpsUnpacker - **DECLARES_METHOD** -> GlobalMapBase.OpsUnpacker.unpackOps (Runtime class dictionary)
- GlobalMapBase.OpsUnpacker - **DECLARES_METHOD** -> GlobalMapBase.OpsUnpacker._appendOp (Runtime class dictionary)
- GlobalMapBase.OpsUnpacker - **DECLARES_METHOD** -> GlobalMapBase.OpsUnpacker._onUnpackedOp (Runtime class dictionary)
- GlobalMapBase.OpsUnpacker - **DECLARES_METHOD** -> GlobalMapBase.OpsUnpacker.storeOp (Runtime class dictionary)
- GlobalMapBase - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)