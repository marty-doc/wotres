# ClientGlobalMap

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/ClientGlobalMap
- **Objects:** 33
- **Updated:** 2026-12-02 10:56:46

## Objects

### ClientGlobalMap

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ClientGlobalMap.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ClientGlobalMap", 
    "Event", 
    "GM_CLIENT_METHOD", 
    "GlobalMapBase", 
    "LOG_DEBUG_DEV", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### ClientGlobalMap.ClientGlobalMap

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ClientGlobalMap__callGlobalMapMethod", 
    "_ClientGlobalMap__getNextRequestID", 
    "_removeBattle", 
    "_removeBattleUnit", 
    "_unpackBattle", 
    "_unpackBattleUnit", 
    "clear", 
    "joinBattle", 
    "keepAlive", 
    "onGlobalMapReply", 
    "onGlobalMapUpdate", 
    "setAccount", 
    "setDevMode", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "GlobalMapBase.GlobalMapBase"
  ]
}

**Additional Topics:** Equipment and Consumables

### ClientGlobalMap.ClientGlobalMap._ClientGlobalMap__callGlobalMapMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

**Additional Topics:** Equipment and Consumables

### ClientGlobalMap.ClientGlobalMap._ClientGlobalMap__getNextRequestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### ClientGlobalMap.ClientGlobalMap._removeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientGlobalMap.ClientGlobalMap._removeBattleUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientGlobalMap.ClientGlobalMap._unpackBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientGlobalMap.ClientGlobalMap._unpackBattleUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientGlobalMap.ClientGlobalMap.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

**Additional Topics:** Equipment and Consumables

### ClientGlobalMap.ClientGlobalMap.joinBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientGlobalMap.ClientGlobalMap.keepAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

**Additional Topics:** Equipment and Consumables

### ClientGlobalMap.ClientGlobalMap.onGlobalMapReply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reqID, resultCode, resultString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

**Additional Topics:** Equipment and Consumables

### ClientGlobalMap.ClientGlobalMap.onGlobalMapUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedOps, packedUpdate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

**Additional Topics:** Equipment and Consumables

### ClientGlobalMap.ClientGlobalMap.setAccount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

**Additional Topics:** Equipment and Consumables

### ClientGlobalMap.ClientGlobalMap.setDevMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### ClientGlobalMap.ClientGlobalMap.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### ClientGlobalMap.ClientGlobalMap.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### ClientGlobalMap.GM_CLIENT_METHOD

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

**Additional Topics:** Equipment and Consumables

### ClientGlobalMap.GlobalMapBase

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

**Additional Topics:** Equipment and Consumables

### ClientGlobalMap.GlobalMapBase._addBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleID, peripheryID, createTime, startTime, localizedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientGlobalMap.GlobalMapBase._addBattleUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleID, strUnitUpdate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientGlobalMap.GlobalMapBase._empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

**Additional Topics:** Equipment and Consumables

### ClientGlobalMap.GlobalMapBase._finishBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientGlobalMap.GlobalMapBase._persist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

**Additional Topics:** Equipment and Consumables

### ClientGlobalMap.GlobalMapBase._removeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientGlobalMap.GlobalMapBase._removeBattleUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientGlobalMap.GlobalMapBase._unpackBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientGlobalMap.GlobalMapBase._unpackBattleUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientGlobalMap.GlobalMapBase.deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pdata)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

**Additional Topics:** Equipment and Consumables

### ClientGlobalMap.GlobalMapBase.pack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

**Additional Topics:** Equipment and Consumables

### ClientGlobalMap.GlobalMapBase.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

**Additional Topics:** Equipment and Consumables

### ClientGlobalMap.GlobalMapBase.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

**Additional Topics:** Equipment and Consumables

### ClientGlobalMap.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

## Relationships

- ClientGlobalMap.ClientGlobalMap - **INHERITS** -> GlobalMapBase.GlobalMapBase (Runtime class __bases__)
- ClientGlobalMap.ClientGlobalMap - **DECLARES_METHOD** -> ClientGlobalMap.ClientGlobalMap._unpackBattleUnit (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap - **DECLARES_METHOD** -> ClientGlobalMap.ClientGlobalMap._removeBattleUnit (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap - **DECLARES_METHOD** -> ClientGlobalMap.ClientGlobalMap.clear (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap - **DECLARES_METHOD** -> ClientGlobalMap.ClientGlobalMap._ClientGlobalMap__callGlobalMapMethod (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap - **DECLARES_METHOD** -> ClientGlobalMap.ClientGlobalMap.onGlobalMapUpdate (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap - **DECLARES_METHOD** -> ClientGlobalMap.ClientGlobalMap.setAccount (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap - **DECLARES_METHOD** -> ClientGlobalMap.ClientGlobalMap._removeBattle (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap - **DECLARES_METHOD** -> ClientGlobalMap.ClientGlobalMap.subscribe (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap - **DECLARES_METHOD** -> ClientGlobalMap.ClientGlobalMap.unsubscribe (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap - **DECLARES_METHOD** -> ClientGlobalMap.ClientGlobalMap._unpackBattle (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap - **DECLARES_METHOD** -> ClientGlobalMap.ClientGlobalMap._ClientGlobalMap__getNextRequestID (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap - **DECLARES_METHOD** -> ClientGlobalMap.ClientGlobalMap.onGlobalMapReply (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap - **DECLARES_METHOD** -> ClientGlobalMap.ClientGlobalMap.joinBattle (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap - **DECLARES_METHOD** -> ClientGlobalMap.ClientGlobalMap.setDevMode (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap - **DECLARES_METHOD** -> ClientGlobalMap.ClientGlobalMap.keepAlive (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase - **INHERITS** -> ops_pack.OpsUnpacker (Runtime class __bases__)
- ClientGlobalMap.GlobalMapBase - **DECLARES_METHOD** -> ClientGlobalMap.GlobalMapBase._persist (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase - **DECLARES_METHOD** -> ClientGlobalMap.GlobalMapBase._unpackBattle (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase - **DECLARES_METHOD** -> ClientGlobalMap.GlobalMapBase._empty (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase - **DECLARES_METHOD** -> ClientGlobalMap.GlobalMapBase._removeBattle (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase - **DECLARES_METHOD** -> ClientGlobalMap.GlobalMapBase.unpack (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase - **DECLARES_METHOD** -> ClientGlobalMap.GlobalMapBase.serialize (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase - **DECLARES_METHOD** -> ClientGlobalMap.GlobalMapBase.deserialize (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase - **DECLARES_METHOD** -> ClientGlobalMap.GlobalMapBase._finishBattle (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase - **DECLARES_METHOD** -> ClientGlobalMap.GlobalMapBase._addBattleUnit (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase - **DECLARES_METHOD** -> ClientGlobalMap.GlobalMapBase._removeBattleUnit (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase - **DECLARES_METHOD** -> ClientGlobalMap.GlobalMapBase._unpackBattleUnit (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase - **DECLARES_METHOD** -> ClientGlobalMap.GlobalMapBase._addBattle (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase - **DECLARES_METHOD** -> ClientGlobalMap.GlobalMapBase.pack (Runtime class dictionary)
- ClientGlobalMap - **IMPORTS** -> Event (Runtime module namespace reference)