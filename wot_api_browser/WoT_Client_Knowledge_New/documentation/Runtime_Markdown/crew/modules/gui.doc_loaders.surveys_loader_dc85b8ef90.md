# gui.doc_loaders.surveys_loader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.doc_loaders.surveys_loader
- **Objects:** 82
- **Updated:** 2026-12-02 11:04:58

## Objects

### gui.doc_loaders.surveys_loader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/doc_loaders/surveys_loader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "AlternativeOneManyQuestion", 
    "AlternativeQuestion", 
    "Condition", 
    "QuantifierTypes", 
    "SoftException", 
    "_AdditionalParam", 
    "_GuiParams", 
    "_Responses", 
    "_SURVEYS", 
    "_SURVEYS_XML_PATH", 
    "_Survey", 
    "_TextParams", 
    "_logger", 
    "_readAlternativeQuestion", 
    "_readCondition", 
    "_readConditions", 
    "_readGuiParameters", 
    "_readLinkedParameters", 
    "_readOptions", 
    "_readQuestion", 
    "_readResponses", 
    "_readSomeSourceSection", 
    "_readSourceSection", 
    "_readSurveys", 
    "absolute_import", 
    "defaultdict", 
    "findFirst", 
    "findQuestionById", 
    "getQuestionClass", 
    "getSurvey", 
    "logging", 
    "namedtuple", 
    "resource_helper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_AlternativeOneManyQuestion__CHOICES_IN_SIMPLE_QUESTION", 
    "_AlternativeOneManyQuestion__MIN_CHOICES_IN_TABLE_QUESTION", 
    "_AlternativeOneManyQuestion__findSavedAnswers", 
    "_AlternativeOneManyQuestion__moveCommonAnswers", 
    "_AlternativeOneManyQuestion__updateAnswers", 
    "synchronizeAnswers"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion._AlternativeOneManyQuestion__findSavedAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (qId, surveyData, choices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion._AlternativeOneManyQuestion__moveCommonAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qId1, qId2, surveyData, choices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion._AlternativeOneManyQuestion__updateAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (qId, surveyData, leftAnswers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion.synchronizeAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData, altQuestion, newAnswers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.AlternativeQuestion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_AlternativeQuestion__isSynchronizedAnswers", 
    "_AlternativeQuestion__questionId", 
    "_alternatives", 
    "clear", 
    "getAlternative", 
    "getAlternatives", 
    "getConditions", 
    "getDependedQuestions", 
    "getLinkedQuestionId", 
    "getQuestionId", 
    "getQuestionType", 
    "isReadyToShow", 
    "isSyncronizedAnswers", 
    "selectAlternative"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.IQuestion"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.AlternativeQuestion.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.AlternativeQuestion.getAlternative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.AlternativeQuestion.getAlternatives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.AlternativeQuestion.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.AlternativeQuestion.getDependedQuestions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.AlternativeQuestion.getLinkedQuestionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.AlternativeQuestion.getQuestionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.AlternativeQuestion.getQuestionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.AlternativeQuestion.isReadyToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.AlternativeQuestion.isSyncronizedAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.AlternativeQuestion.selectAlternative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.Condition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_Condition__isRequiredAnswer", 
    "_Condition__mapboxCtrl", 
    "_Condition__quantifier", 
    "_Condition__requiredAnswers", 
    "_Condition__requiredOptionId", 
    "_Condition__requiredQuestionId", 
    "clear", 
    "isValid", 
    "requiredQuestionId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader.Condition.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.Condition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader.Condition.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.Condition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader.Condition.requiredQuestionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader.Condition"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.QuantifierTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MULTIPLE", 
    "SINGLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "hasValue"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader.QuantifierTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.QuantifierTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader.QuantifierTypes.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.QuantifierTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader.SoftException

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.doc_loaders.surveys_loader._AdditionalParam

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_AdditionalParam(fromQuestion, answers, options)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "answers", 
    "fromQuestion", 
    "options"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader._AdditionalParam._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader._AdditionalParam"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._AdditionalParam._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _AdditionalParam object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader._AdditionalParam"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._AdditionalParam._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _AdditionalParam object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader._AdditionalParam"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._AdditionalParam.answers

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._AdditionalParam"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._AdditionalParam.fromQuestion

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._AdditionalParam"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader._AdditionalParam.options

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._AdditionalParam"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._GuiParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_GuiParams(pathPrefix, image, showIcons, useMapId, useLinkedParams)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "image", 
    "pathPrefix", 
    "showIcons", 
    "useLinkedParams", 
    "useMapId"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.doc_loaders.surveys_loader._GuiParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader._GuiParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._GuiParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _GuiParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader._GuiParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._GuiParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _GuiParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader._GuiParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._GuiParams.image

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._GuiParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._GuiParams.pathPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._GuiParams"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.doc_loaders.surveys_loader._GuiParams.showIcons

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._GuiParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._GuiParams.useLinkedParams

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._GuiParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._GuiParams.useMapId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._GuiParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._Responses

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_Responses(variants, responseGroups)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "responseGroups", 
    "variants"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._Responses._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader._Responses"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._Responses._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _Responses object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader._Responses"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._Responses._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _Responses object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader._Responses"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._Responses.responseGroups

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._Responses"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._Responses.variants

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._Responses"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._SURVEYS

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._SURVEYS_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/surveys.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.doc_loaders.surveys_loader._Survey

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_Survey(surveyGroup, surveyId, questions)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "questions", 
    "surveyGroup", 
    "surveyId"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader._Survey._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader._Survey"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._Survey._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _Survey object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader._Survey"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._Survey._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _Survey object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader._Survey"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._Survey.questions

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._Survey"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader._Survey.surveyGroup

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._Survey"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._Survey.surveyId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._Survey"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._TextParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_TextParams(param, isJoined)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isJoined", 
    "param"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.doc_loaders.surveys_loader._TextParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader._TextParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.doc_loaders.surveys_loader._TextParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _TextParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader._TextParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.doc_loaders.surveys_loader._TextParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _TextParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader._TextParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.doc_loaders.surveys_loader._TextParams.isJoined

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._TextParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.doc_loaders.surveys_loader._TextParams.param

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._TextParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.doc_loaders.surveys_loader._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.doc_loaders.surveys_loader._readAlternativeQuestion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (surveyGroup, questionSection, questionTypes, qId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader._readCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, isRequired)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._readConditions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, isRequired)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._readGuiParameters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._readLinkedParameters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._readOptions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._readQuestion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (surveyGroup, questionSection, questionTypes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader._readResponses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader._readSomeSourceSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, sectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.doc_loaders.surveys_loader._readSourceSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.doc_loaders.surveys_loader._readSurveys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.surveys_loader.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader.findQuestionById

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qId, questions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.getQuestionClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questionType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.doc_loaders.surveys_loader.getSurvey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType, surveyId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.surveys_loader.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.doc_loaders.surveys_loader.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.doc_loaders.surveys_loader.defaultdict - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.defaultdict.copy (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._Survey - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.surveys_loader._Survey - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader._Survey._replace (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._Survey - **DECLARES_PROPERTY** -> gui.doc_loaders.surveys_loader._Survey.surveyGroup (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._Survey - **DECLARES_PROPERTY** -> gui.doc_loaders.surveys_loader._Survey.questions (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._Survey - **DECLARES_PROPERTY** -> gui.doc_loaders.surveys_loader._Survey.surveyId (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._Survey - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader._Survey._asdict (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._Survey - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader._Survey._make (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.QuantifierTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.doc_loaders.surveys_loader.QuantifierTypes - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.QuantifierTypes._member_type_ (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.QuantifierTypes - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.QuantifierTypes.hasValue (Runtime class dictionary)
- gui.doc_loaders.surveys_loader - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.doc_loaders.surveys_loader._Responses - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.surveys_loader._Responses - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader._Responses._make (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._Responses - **DECLARES_PROPERTY** -> gui.doc_loaders.surveys_loader._Responses.responseGroups (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._Responses - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader._Responses._replace (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._Responses - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader._Responses._asdict (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._Responses - **DECLARES_PROPERTY** -> gui.doc_loaders.surveys_loader._Responses.variants (Runtime property descriptor)
- gui.doc_loaders.surveys_loader.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.doc_loaders.surveys_loader._TextParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.surveys_loader._TextParams - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader._TextParams._make (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._TextParams - **DECLARES_PROPERTY** -> gui.doc_loaders.surveys_loader._TextParams.param (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._TextParams - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader._TextParams._replace (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._TextParams - **DECLARES_PROPERTY** -> gui.doc_loaders.surveys_loader._TextParams.isJoined (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._TextParams - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader._TextParams._asdict (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._GuiParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.surveys_loader._GuiParams - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader._GuiParams._make (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._GuiParams - **DECLARES_PROPERTY** -> gui.doc_loaders.surveys_loader._GuiParams.image (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._GuiParams - **DECLARES_PROPERTY** -> gui.doc_loaders.surveys_loader._GuiParams.useLinkedParams (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._GuiParams - **DECLARES_PROPERTY** -> gui.doc_loaders.surveys_loader._GuiParams.showIcons (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._GuiParams - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader._GuiParams._replace (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._GuiParams - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader._GuiParams._asdict (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._GuiParams - **DECLARES_PROPERTY** -> gui.doc_loaders.surveys_loader._GuiParams.useMapId (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._GuiParams - **DECLARES_PROPERTY** -> gui.doc_loaders.surveys_loader._GuiParams.pathPrefix (Runtime property descriptor)
- gui.doc_loaders.surveys_loader - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.doc_loaders.surveys_loader.AlternativeQuestion - **INHERITS** -> gui.mapbox.mapbox_survey_helper.IQuestion (Runtime class __bases__)
- gui.doc_loaders.surveys_loader.AlternativeQuestion - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.AlternativeQuestion.isSyncronizedAnswers (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.AlternativeQuestion.getAlternatives (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.AlternativeQuestion.getAlternative (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.AlternativeQuestion.getQuestionType (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.AlternativeQuestion.selectAlternative (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.AlternativeQuestion.getQuestionId (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.AlternativeQuestion.isReadyToShow (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.AlternativeQuestion.getConditions (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.AlternativeQuestion.getDependedQuestions (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.AlternativeQuestion.getLinkedQuestionId (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.AlternativeQuestion.clear (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion - **INHERITS** -> gui.mapbox.mapbox_survey_helper.AlternativeQuestion (Runtime class __bases__)
- gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion.synchronizeAnswers (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion._AlternativeOneManyQuestion__moveCommonAnswers (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion._AlternativeOneManyQuestion__findSavedAnswers (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion._AlternativeOneManyQuestion__updateAnswers (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._AdditionalParam - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.surveys_loader._AdditionalParam - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader._AdditionalParam._make (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._AdditionalParam - **DECLARES_PROPERTY** -> gui.doc_loaders.surveys_loader._AdditionalParam.answers (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._AdditionalParam - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader._AdditionalParam._replace (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._AdditionalParam - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader._AdditionalParam._asdict (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._AdditionalParam - **DECLARES_PROPERTY** -> gui.doc_loaders.surveys_loader._AdditionalParam.fromQuestion (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._AdditionalParam - **DECLARES_PROPERTY** -> gui.doc_loaders.surveys_loader._AdditionalParam.options (Runtime property descriptor)
- gui.doc_loaders.surveys_loader - **IMPORTS** -> resource_helper (Runtime module namespace reference)
- gui.doc_loaders.surveys_loader.Condition - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.surveys_loader.Condition - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.Condition.isValid (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.Condition - **DECLARES_METHOD** -> gui.doc_loaders.surveys_loader.Condition.clear (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.Condition - **DECLARES_PROPERTY** -> gui.doc_loaders.surveys_loader.Condition.requiredQuestionId (Runtime property descriptor)