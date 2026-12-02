# items.readers.skills_readers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/items.readers.skills_readers
- **Objects:** 47
- **Updated:** 2026-12-02 11:20:16

## Objects

### items.readers.skills_readers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/readers/skills_readers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "IS_CLIENT", 
    "IS_WEB", 
    "ParamMeasureType", 
    "ParamSignType", 
    "ResMgr", 
    "SkillDescrsArg", 
    "SkillTypeName", 
    "SkillUISettings", 
    "TTCParamsArg", 
    "TTC_TOOLTIP_SECTIONS", 
    "_g_skillConfigReaders", 
    "_readBrotherhoodSkill", 
    "_readCommanderEnemyShotPredictorSkill", 
    "_readCommanderSkillWithDelaySkill", 
    "_readCommanderTutorSkill", 
    "_readCommonSkill", 
    "_readCrewMasterySkill", 
    "_readDescrArgs", 
    "_readRole", 
    "_readSkillBasics", 
    "_readTTCParams", 
    "_readUISettings", 
    "_xml", 
    "absolute_import", 
    "component_constants", 
    "namedtuple", 
    "readAutoFillConfig", 
    "readSkillsConfig", 
    "skills_components", 
    "skills_constants"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### items.readers.skills_readers.IS_WEB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.ParamMeasureType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "METERS", 
    "MPH", 
    "PERCENTS", 
    "PERCENT_GAP", 
    "SECONDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.ParamSignType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "MINUS", 
    "PLUS", 
    "SIGN_LESS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.SkillDescrsArg

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SkillDescrsArg(situational, name, measureType, sign, value, isKpiVisible)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isKpiVisible", 
    "measureType", 
    "name", 
    "sign", 
    "situational", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.SkillDescrsArg._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.skills_readers.SkillDescrsArg"
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.SkillDescrsArg._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SkillDescrsArg object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.skills_readers.SkillDescrsArg"
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.SkillDescrsArg._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SkillDescrsArg object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.skills_readers.SkillDescrsArg"
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.SkillDescrsArg.isKpiVisible

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillDescrsArg"
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.SkillDescrsArg.measureType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillDescrsArg"
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.SkillDescrsArg.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillDescrsArg"
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.SkillDescrsArg.sign

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillDescrsArg"
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.SkillDescrsArg.situational

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillDescrsArg"
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.SkillDescrsArg.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillDescrsArg"
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.SkillTypeName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "COMMANDER_SPECIAL", 
    "COMMON", 
    "MAIN", 
    "SITUATIONAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.SkillUISettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SkillUISettings(tooltipSection, typeName, kpi, params, descrArgs)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "descrArgs", 
    "kpi", 
    "params", 
    "tooltipSection", 
    "typeName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### items.readers.skills_readers.SkillUISettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.skills_readers.SkillUISettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### items.readers.skills_readers.SkillUISettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SkillUISettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.skills_readers.SkillUISettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### items.readers.skills_readers.SkillUISettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SkillUISettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.skills_readers.SkillUISettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### items.readers.skills_readers.SkillUISettings.descrArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillUISettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### items.readers.skills_readers.SkillUISettings.kpi

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillUISettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### items.readers.skills_readers.SkillUISettings.params

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillUISettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### items.readers.skills_readers.SkillUISettings.tooltipSection

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillUISettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### items.readers.skills_readers.SkillUISettings.typeName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillUISettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### items.readers.skills_readers.TTCParamsArg

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TTCParamsArg(name, situational, value)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "situational", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.TTCParamsArg._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.skills_readers.TTCParamsArg"
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.TTCParamsArg._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TTCParamsArg object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.skills_readers.TTCParamsArg"
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.TTCParamsArg._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TTCParamsArg object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.skills_readers.TTCParamsArg"
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.TTCParamsArg.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.TTCParamsArg"
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.TTCParamsArg.situational

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.TTCParamsArg"
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.TTCParamsArg.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.TTCParamsArg"
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.TTC_TOOLTIP_SECTIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CREW_MASTERY", 
    "EQUIPMENT", 
    "SKILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### items.readers.skills_readers._readBrotherhoodSkill

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers._readCommanderEnemyShotPredictorSkill

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers._readCommanderSkillWithDelaySkill

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### items.readers.skills_readers._readCommanderTutorSkill

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers._readCommonSkill

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers._readCrewMasterySkill

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers._readDescrArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers._readRole

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers._readSkillBasics

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers._readTTCParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers._readUISettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### items.readers.skills_readers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.skills_readers.readAutoFillConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### items.readers.skills_readers.readSkillsConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

## Relationships

- items.readers.skills_readers.SkillUISettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.readers.skills_readers.SkillUISettings - **DECLARES_METHOD** -> items.readers.skills_readers.SkillUISettings._make (Runtime class dictionary)
- items.readers.skills_readers.SkillUISettings - **DECLARES_PROPERTY** -> items.readers.skills_readers.SkillUISettings.typeName (Runtime property descriptor)
- items.readers.skills_readers.SkillUISettings - **DECLARES_METHOD** -> items.readers.skills_readers.SkillUISettings._asdict (Runtime class dictionary)
- items.readers.skills_readers.SkillUISettings - **DECLARES_PROPERTY** -> items.readers.skills_readers.SkillUISettings.tooltipSection (Runtime property descriptor)
- items.readers.skills_readers.SkillUISettings - **DECLARES_PROPERTY** -> items.readers.skills_readers.SkillUISettings.descrArgs (Runtime property descriptor)
- items.readers.skills_readers.SkillUISettings - **DECLARES_METHOD** -> items.readers.skills_readers.SkillUISettings._replace (Runtime class dictionary)
- items.readers.skills_readers.SkillUISettings - **DECLARES_PROPERTY** -> items.readers.skills_readers.SkillUISettings.params (Runtime property descriptor)
- items.readers.skills_readers.SkillUISettings - **DECLARES_PROPERTY** -> items.readers.skills_readers.SkillUISettings.kpi (Runtime property descriptor)
- items.readers.skills_readers.SkillDescrsArg - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.readers.skills_readers.SkillDescrsArg - **DECLARES_PROPERTY** -> items.readers.skills_readers.SkillDescrsArg.measureType (Runtime property descriptor)
- items.readers.skills_readers.SkillDescrsArg - **DECLARES_METHOD** -> items.readers.skills_readers.SkillDescrsArg._make (Runtime class dictionary)
- items.readers.skills_readers.SkillDescrsArg - **DECLARES_PROPERTY** -> items.readers.skills_readers.SkillDescrsArg.sign (Runtime property descriptor)
- items.readers.skills_readers.SkillDescrsArg - **DECLARES_METHOD** -> items.readers.skills_readers.SkillDescrsArg._replace (Runtime class dictionary)
- items.readers.skills_readers.SkillDescrsArg - **DECLARES_METHOD** -> items.readers.skills_readers.SkillDescrsArg._asdict (Runtime class dictionary)
- items.readers.skills_readers.SkillDescrsArg - **DECLARES_PROPERTY** -> items.readers.skills_readers.SkillDescrsArg.name (Runtime property descriptor)
- items.readers.skills_readers.SkillDescrsArg - **DECLARES_PROPERTY** -> items.readers.skills_readers.SkillDescrsArg.value (Runtime property descriptor)
- items.readers.skills_readers.SkillDescrsArg - **DECLARES_PROPERTY** -> items.readers.skills_readers.SkillDescrsArg.situational (Runtime property descriptor)
- items.readers.skills_readers.SkillDescrsArg - **DECLARES_PROPERTY** -> items.readers.skills_readers.SkillDescrsArg.isKpiVisible (Runtime property descriptor)
- items.readers.skills_readers - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- items.readers.skills_readers.TTCParamsArg - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.readers.skills_readers.TTCParamsArg - **DECLARES_PROPERTY** -> items.readers.skills_readers.TTCParamsArg.name (Runtime property descriptor)
- items.readers.skills_readers.TTCParamsArg - **DECLARES_METHOD** -> items.readers.skills_readers.TTCParamsArg._make (Runtime class dictionary)
- items.readers.skills_readers.TTCParamsArg - **DECLARES_PROPERTY** -> items.readers.skills_readers.TTCParamsArg.value (Runtime property descriptor)
- items.readers.skills_readers.TTCParamsArg - **DECLARES_METHOD** -> items.readers.skills_readers.TTCParamsArg._replace (Runtime class dictionary)
- items.readers.skills_readers.TTCParamsArg - **DECLARES_METHOD** -> items.readers.skills_readers.TTCParamsArg._asdict (Runtime class dictionary)
- items.readers.skills_readers.TTCParamsArg - **DECLARES_PROPERTY** -> items.readers.skills_readers.TTCParamsArg.situational (Runtime property descriptor)
- items.readers.skills_readers.SkillTypeName - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.readers.skills_readers.TTC_TOOLTIP_SECTIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.readers.skills_readers - **IMPORTS** -> items.components.skills_components (Runtime module namespace reference)
- items.readers.skills_readers - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- items.readers.skills_readers.ParamSignType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.readers.skills_readers - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.readers.skills_readers - **IMPORTS** -> items.components.skills_constants (Runtime module namespace reference)
- items.readers.skills_readers.ParamMeasureType - **INHERITS** -> __builtin__.object (Runtime class __bases__)