# gui.battle_results.reusable.records

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.reusable.records
- **Objects:** 60
- **Updated:** 2026-12-02 11:04:40

## Objects

### gui.battle_results.reusable.records

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/reusable/records.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CoefficientReplayRecord", 
    "FactorReplayRecord", 
    "LOG_ERROR", 
    "RawRecords", 
    "RecordsIterator", 
    "ReplayRecord", 
    "ReplayRecords", 
    "ResultRecord", 
    "SubReplayRecord", 
    "ValueReplay", 
    "_SUPPORTED_OPS", 
    "collectReplayRecordMap", 
    "convertFactorToPercent", 
    "makeReplayValueRound", 
    "operator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.records.CoefficientReplayRecord

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ReplayRecord"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.CoefficientReplayRecord.getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.CoefficientReplayRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.FactorReplayRecord

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFactor", 
    "getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ReplayRecord"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.FactorReplayRecord.getFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.FactorReplayRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.FactorReplayRecord.getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.FactorReplayRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.records.RawRecords

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_records", 
    "getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ResultRecord"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.records.RawRecords.getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.RawRecords"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.records.RecordsIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_indexes", 
    "_rebuild", 
    "_seq", 
    "_sum", 
    "addRecords", 
    "findRecord", 
    "getFactor", 
    "getRecord", 
    "next"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ResultRecord"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.records.RecordsIterator._rebuild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.RecordsIterator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.records.RecordsIterator._sum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.RecordsIterator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.records.RecordsIterator.addRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.RecordsIterator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.records.RecordsIterator.findRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.RecordsIterator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.records.RecordsIterator.getFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.RecordsIterator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.records.RecordsIterator.getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.RecordsIterator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.records.RecordsIterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.RecordsIterator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.records.ReplayRecord

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_diff", 
    "_getFactor", 
    "_name", 
    "_value", 
    "getName", 
    "getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ResultRecord"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ReplayRecord._getFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ReplayRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ReplayRecord.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ReplayRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ReplayRecord.getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ReplayRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ReplayRecords

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_addRecord", 
    "_getRecord", 
    "_records", 
    "findRecord", 
    "getFactor", 
    "getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ResultRecord"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ReplayRecords._addRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, op, name, value, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ReplayRecords"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ReplayRecords._getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ReplayRecords"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ReplayRecords.findRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ReplayRecords"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ReplayRecords.getFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ReplayRecords"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ReplayRecords.getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ReplayRecords"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ResultRecord

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "findRecord", 
    "getFactor", 
    "getRecord"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.records.ResultRecord.findRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ResultRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.records.ResultRecord.getFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ResultRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.records.ResultRecord.getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ResultRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.records.SubReplayRecord

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ReplayRecord"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.SubReplayRecord.getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.SubReplayRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ADD", 
    "ADDCOEFF", 
    "DIV", 
    "FACTOR", 
    "LAST", 
    "MUL", 
    "SET", 
    "SUB", 
    "SUBCOEFF", 
    "TAG", 
    "_ValueReplay__OPERATORS", 
    "_ValueReplay__addCoeffImpl", 
    "_ValueReplay__checkParam", 
    "_ValueReplay__getFactorValue", 
    "_ValueReplay__opAdd", 
    "_ValueReplay__opAddCoeff", 
    "_ValueReplay__opFactor", 
    "_ValueReplay__opMul", 
    "_ValueReplay__opSet", 
    "_ValueReplay__opSub", 
    "_ValueReplay__opSubCoeff", 
    "_ValueReplay__opTag", 
    "_ValueReplay__setInitial", 
    "_ValueReplay__validate", 
    "addMultipliedValue", 
    "applyFactorToTag", 
    "getDiffForTag", 
    "makeStepCompDescr", 
    "pack", 
    "parseStepCompDescr", 
    "recordName", 
    "subMultipliedValue", 
    "tag", 
    "unpack"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__addCoeffImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initial, value, coeff, op)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__checkParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__getFactorValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__opAdd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__opAddCoeff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__opFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__opMul

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__opSet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__opSub

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__opSubCoeff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__opTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__setInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__validate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording, Security and Validation

### gui.battle_results.reusable.records.ValueReplay.addMultipliedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, coeff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay.applyFactorToTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay.getDiffForTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seekForTagName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay.makeStepCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (op, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay.parseStepCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedStep)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay.recordName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay.subMultipliedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, coeff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay.tag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.ValueReplay.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.collectReplayRecordMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_results.reusable.records.convertFactorToPercent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (factor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.records.makeReplayValueRound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

## Relationships

- gui.battle_results.reusable.records.SubReplayRecord - **INHERITS** -> gui.battle_results.reusable.records.ReplayRecord (Runtime class __bases__)
- gui.battle_results.reusable.records.SubReplayRecord - **DECLARES_METHOD** -> gui.battle_results.reusable.records.SubReplayRecord.getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.FactorReplayRecord - **INHERITS** -> gui.battle_results.reusable.records.ReplayRecord (Runtime class __bases__)
- gui.battle_results.reusable.records.FactorReplayRecord - **DECLARES_METHOD** -> gui.battle_results.reusable.records.FactorReplayRecord.getFactor (Runtime class dictionary)
- gui.battle_results.reusable.records.FactorReplayRecord - **DECLARES_METHOD** -> gui.battle_results.reusable.records.FactorReplayRecord.getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.RawRecords - **INHERITS** -> gui.battle_results.reusable.records.ResultRecord (Runtime class __bases__)
- gui.battle_results.reusable.records.RawRecords - **DECLARES_METHOD** -> gui.battle_results.reusable.records.RawRecords.getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.ReplayRecords - **INHERITS** -> gui.battle_results.reusable.records.ResultRecord (Runtime class __bases__)
- gui.battle_results.reusable.records.ReplayRecords - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ReplayRecords.findRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.ReplayRecords - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ReplayRecords.getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.ReplayRecords - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ReplayRecords.getFactor (Runtime class dictionary)
- gui.battle_results.reusable.records.ReplayRecords - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ReplayRecords._getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.ReplayRecords - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ReplayRecords._addRecord (Runtime class dictionary)
- gui.battle_results.reusable.records - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay.getDiffForTag (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay.parseStepCompDescr (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay._ValueReplay__opTag (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay._ValueReplay__validate (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_PROPERTY** -> gui.battle_results.reusable.records.ValueReplay.recordName (Runtime property descriptor)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay._ValueReplay__checkParam (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay._ValueReplay__opSet (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay._ValueReplay__addCoeffImpl (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay._ValueReplay__opAddCoeff (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay._ValueReplay__getFactorValue (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay.tag (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay.makeStepCompDescr (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay._ValueReplay__setInitial (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay._ValueReplay__opFactor (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay.unpack (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay._ValueReplay__opSubCoeff (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay._ValueReplay__opAdd (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay._ValueReplay__opMul (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay.subMultipliedValue (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay.addMultipliedValue (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay._ValueReplay__opSub (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay.applyFactorToTag (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ValueReplay.pack (Runtime class dictionary)
- gui.battle_results.reusable.records.CoefficientReplayRecord - **INHERITS** -> gui.battle_results.reusable.records.ReplayRecord (Runtime class __bases__)
- gui.battle_results.reusable.records.CoefficientReplayRecord - **DECLARES_METHOD** -> gui.battle_results.reusable.records.CoefficientReplayRecord.getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.ResultRecord - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.records.ResultRecord - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ResultRecord.getFactor (Runtime class dictionary)
- gui.battle_results.reusable.records.ResultRecord - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ResultRecord.findRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.ResultRecord - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ResultRecord.getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.ReplayRecord - **INHERITS** -> gui.battle_results.reusable.records.ResultRecord (Runtime class __bases__)
- gui.battle_results.reusable.records.ReplayRecord - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ReplayRecord.getName (Runtime class dictionary)
- gui.battle_results.reusable.records.ReplayRecord - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ReplayRecord._getFactor (Runtime class dictionary)
- gui.battle_results.reusable.records.ReplayRecord - **DECLARES_METHOD** -> gui.battle_results.reusable.records.ReplayRecord.getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.RecordsIterator - **INHERITS** -> gui.battle_results.reusable.records.ResultRecord (Runtime class __bases__)
- gui.battle_results.reusable.records.RecordsIterator - **DECLARES_METHOD** -> gui.battle_results.reusable.records.RecordsIterator._rebuild (Runtime class dictionary)
- gui.battle_results.reusable.records.RecordsIterator - **DECLARES_METHOD** -> gui.battle_results.reusable.records.RecordsIterator.findRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.RecordsIterator - **DECLARES_METHOD** -> gui.battle_results.reusable.records.RecordsIterator.getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.RecordsIterator - **DECLARES_METHOD** -> gui.battle_results.reusable.records.RecordsIterator.next (Runtime class dictionary)
- gui.battle_results.reusable.records.RecordsIterator - **DECLARES_METHOD** -> gui.battle_results.reusable.records.RecordsIterator._sum (Runtime class dictionary)
- gui.battle_results.reusable.records.RecordsIterator - **DECLARES_METHOD** -> gui.battle_results.reusable.records.RecordsIterator.getFactor (Runtime class dictionary)
- gui.battle_results.reusable.records.RecordsIterator - **DECLARES_METHOD** -> gui.battle_results.reusable.records.RecordsIterator.addRecords (Runtime class dictionary)