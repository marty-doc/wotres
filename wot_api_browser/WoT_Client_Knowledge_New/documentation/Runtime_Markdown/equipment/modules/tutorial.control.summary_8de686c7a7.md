# tutorial.control.summary

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial.control.summary
- **Objects:** 20
- **Updated:** 2026-12-02 11:23:07

## Objects

### tutorial.control.summary

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/control/summary.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FlagSummary", 
    "FunctionalVarSet", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "VarSummary", 
    "_Flag", 
    "absolute_import", 
    "listvalues", 
    "viewvalues"
  ]
}

### tutorial.control.summary.FlagSummary

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "activateFlag", 
    "addFlag", 
    "deactivateFlag", 
    "getDict", 
    "isActiveFlag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.summary.FlagSummary.activateFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flagName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.summary.FlagSummary"
}

### tutorial.control.summary.FlagSummary.addFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flagName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.summary.FlagSummary"
}

### tutorial.control.summary.FlagSummary.deactivateFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flagName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.summary.FlagSummary"
}

### tutorial.control.summary.FlagSummary.getDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.summary.FlagSummary"
}

### tutorial.control.summary.FlagSummary.isActiveFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flagName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.summary.FlagSummary"
}

### tutorial.control.summary.FunctionalVarSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getFirstActual"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.summary.FunctionalVarSet.getFirstActual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.summary.FunctionalVarSet"
}

### tutorial.control.summary.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### tutorial.control.summary.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tutorial.control.summary.VarSummary

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "get", 
    "set"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.summary.VarSummary.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.summary.VarSummary"
}

### tutorial.control.summary.VarSummary.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, varID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.summary.VarSummary"
}

### tutorial.control.summary._Flag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "isActive"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.summary._Flag.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.summary._Flag"
}

### tutorial.control.summary._Flag.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.summary._Flag"
}

### tutorial.control.summary._Flag.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.summary._Flag"
}

### tutorial.control.summary.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tutorial.control.summary.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- tutorial.control.summary._Flag - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.summary._Flag - **DECLARES_METHOD** -> tutorial.control.summary._Flag.activate (Runtime class dictionary)
- tutorial.control.summary._Flag - **DECLARES_METHOD** -> tutorial.control.summary._Flag.isActive (Runtime class dictionary)
- tutorial.control.summary._Flag - **DECLARES_METHOD** -> tutorial.control.summary._Flag.deactivate (Runtime class dictionary)
- tutorial.control.summary.FunctionalVarSet - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.summary.FunctionalVarSet - **DECLARES_METHOD** -> tutorial.control.summary.FunctionalVarSet.getFirstActual (Runtime class dictionary)
- tutorial.control.summary.FlagSummary - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.summary.FlagSummary - **DECLARES_METHOD** -> tutorial.control.summary.FlagSummary.getDict (Runtime class dictionary)
- tutorial.control.summary.FlagSummary - **DECLARES_METHOD** -> tutorial.control.summary.FlagSummary.deactivateFlag (Runtime class dictionary)
- tutorial.control.summary.FlagSummary - **DECLARES_METHOD** -> tutorial.control.summary.FlagSummary.addFlag (Runtime class dictionary)
- tutorial.control.summary.FlagSummary - **DECLARES_METHOD** -> tutorial.control.summary.FlagSummary.isActiveFlag (Runtime class dictionary)
- tutorial.control.summary.FlagSummary - **DECLARES_METHOD** -> tutorial.control.summary.FlagSummary.activateFlag (Runtime class dictionary)
- tutorial.control.summary.VarSummary - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.summary.VarSummary - **DECLARES_METHOD** -> tutorial.control.summary.VarSummary.set (Runtime class dictionary)
- tutorial.control.summary.VarSummary - **DECLARES_METHOD** -> tutorial.control.summary.VarSummary.get (Runtime class dictionary)