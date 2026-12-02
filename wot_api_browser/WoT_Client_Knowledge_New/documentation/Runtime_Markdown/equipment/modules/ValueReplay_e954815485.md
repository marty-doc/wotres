# ValueReplay

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/ValueReplay
- **Objects:** 45
- **Updated:** 2026-12-02 10:57:08

## Objects

### ValueReplay

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/ValueReplay.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BattleResults", 
    "BitCoder", 
    "SoftException", 
    "ValueReplay", 
    "ValueReplayConnector", 
    "absolute_import", 
    "battleResultsConfig", 
    "makeFactor10", 
    "makeFactor100", 
    "old_div", 
    "round_py2_style_int", 
    "struct", 
    "viewvalues"
  ]
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.BattleResults

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### ValueReplay.BitCoder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "checkFit", 
    "emplace", 
    "extract", 
    "mask"
  ], 
  "bases": []
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.BitCoder.checkFit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldIndex, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.BitCoder"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.BitCoder.emplace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *fields)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.BitCoder"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.BitCoder.extract

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bitField)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.BitCoder"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.BitCoder.mask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.BitCoder"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics, Replays and Battle Recording

### ValueReplay.ValueReplay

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

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay._ValueReplay__addCoeffImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initial, value, coeff, op)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay._ValueReplay__checkParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay._ValueReplay__getFactorValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay._ValueReplay__opAdd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay._ValueReplay__opAddCoeff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay._ValueReplay__opFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay._ValueReplay__opMul

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay._ValueReplay__opSet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay._ValueReplay__opSub

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay._ValueReplay__opSubCoeff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay._ValueReplay__opTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay._ValueReplay__setInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay._ValueReplay__validate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording, Security and Validation

### ValueReplay.ValueReplay.addMultipliedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, coeff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay.applyFactorToTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay.getDiffForTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seekForTagName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay.makeStepCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (op, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay.parseStepCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedStep)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay.recordName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay.subMultipliedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, coeff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay.tag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplay.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplay"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplayConnector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_ValueReplayConnector__getSecondValueByIndex", 
    "_ValueReplayConnector__getSecondValueByName", 
    "_ValueReplayConnector__splitName", 
    "_battleResults", 
    "_battleResultsStruct", 
    "_bitCoder", 
    "index", 
    "indexToNames", 
    "makeIndex", 
    "parseIndex"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplayConnector._ValueReplayConnector__getSecondValueByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cont, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplayConnector"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplayConnector._ValueReplayConnector__getSecondValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cont, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplayConnector"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplayConnector._ValueReplayConnector__splitName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplayConnector"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplayConnector.index

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplayConnector"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplayConnector.indexToNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplayConnector"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplayConnector.makeIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (paramIndex, paramSubIndex, secondParamIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplayConnector"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.ValueReplayConnector.parseIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ValueReplay.ValueReplayConnector"
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.makeFactor10

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (factor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.makeFactor100

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (factor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Replays and Battle Recording

### ValueReplay.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Replays and Battle Recording

### ValueReplay.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Replays and Battle Recording

## Relationships

- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay.getDiffForTag (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay.parseStepCompDescr (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay._ValueReplay__opTag (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay._ValueReplay__validate (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_PROPERTY** -> ValueReplay.ValueReplay.recordName (Runtime property descriptor)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay._ValueReplay__checkParam (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay._ValueReplay__opSet (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay._ValueReplay__addCoeffImpl (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay._ValueReplay__opAddCoeff (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay._ValueReplay__getFactorValue (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay.tag (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay.makeStepCompDescr (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay._ValueReplay__setInitial (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay._ValueReplay__opFactor (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay.unpack (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay._ValueReplay__opSubCoeff (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay._ValueReplay__opAdd (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay._ValueReplay__opMul (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay.subMultipliedValue (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay.addMultipliedValue (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay._ValueReplay__opSub (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay.applyFactorToTag (Runtime class dictionary)
- ValueReplay.ValueReplay - **DECLARES_METHOD** -> ValueReplay.ValueReplay.pack (Runtime class dictionary)
- ValueReplay - **IMPORTS** -> struct (Runtime module namespace reference)
- ValueReplay.BitCoder - **DECLARES_METHOD** -> ValueReplay.BitCoder.emplace (Runtime class dictionary)
- ValueReplay.BitCoder - **DECLARES_METHOD** -> ValueReplay.BitCoder.checkFit (Runtime class dictionary)
- ValueReplay.BitCoder - **DECLARES_METHOD** -> ValueReplay.BitCoder.mask (Runtime class dictionary)
- ValueReplay.BitCoder - **DECLARES_METHOD** -> ValueReplay.BitCoder.extract (Runtime class dictionary)
- ValueReplay.BattleResults - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- ValueReplay.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- ValueReplay.ValueReplayConnector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ValueReplay.ValueReplayConnector - **DECLARES_METHOD** -> ValueReplay.ValueReplayConnector.index (Runtime class dictionary)
- ValueReplay.ValueReplayConnector - **DECLARES_METHOD** -> ValueReplay.ValueReplayConnector._ValueReplayConnector__getSecondValueByName (Runtime class dictionary)
- ValueReplay.ValueReplayConnector - **DECLARES_METHOD** -> ValueReplay.ValueReplayConnector.indexToNames (Runtime class dictionary)
- ValueReplay.ValueReplayConnector - **DECLARES_METHOD** -> ValueReplay.ValueReplayConnector._ValueReplayConnector__splitName (Runtime class dictionary)
- ValueReplay.ValueReplayConnector - **DECLARES_METHOD** -> ValueReplay.ValueReplayConnector._ValueReplayConnector__getSecondValueByIndex (Runtime class dictionary)
- ValueReplay.ValueReplayConnector - **DECLARES_METHOD** -> ValueReplay.ValueReplayConnector.makeIndex (Runtime class dictionary)
- ValueReplay.ValueReplayConnector - **DECLARES_METHOD** -> ValueReplay.ValueReplayConnector.parseIndex (Runtime class dictionary)