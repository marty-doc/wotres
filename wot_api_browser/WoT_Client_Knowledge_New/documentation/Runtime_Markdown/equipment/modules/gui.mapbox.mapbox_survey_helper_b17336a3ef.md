# gui.mapbox.mapbox_survey_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.mapbox.mapbox_survey_helper
- **Objects:** 113
- **Updated:** 2026-12-02 11:14:35

## Objects

### gui.mapbox.mapbox_survey_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/mapbox/mapbox_survey_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "AlternativeOneManyQuestion", 
    "AlternativeQuestion", 
    "Condition", 
    "Enum", 
    "IMapboxController", 
    "IQuestion", 
    "QuantifierTypes", 
    "Question", 
    "QuestionType", 
    "R", 
    "_ImageQuestion", 
    "_InteractiveMapQuestion", 
    "_MulptipleChoiceQuestion", 
    "_STR_PATH", 
    "_SUPPORTED_QUESTION_TYPES", 
    "_TableQuestion", 
    "_TextQuestion", 
    "_VehicleQuestion", 
    "_logger", 
    "backport", 
    "dependency", 
    "findFirst", 
    "findQuestionById", 
    "first", 
    "getQuestionClass", 
    "json", 
    "logging", 
    "replaceHyphenToUnderscore", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion._AlternativeOneManyQuestion__findSavedAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (qId, surveyData, choices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion._AlternativeOneManyQuestion__moveCommonAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qId1, qId2, surveyData, choices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion._AlternativeOneManyQuestion__updateAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (qId, surveyData, leftAnswers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion.synchronizeAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData, altQuestion, newAnswers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getAlternative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getAlternatives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getDependedQuestions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getLinkedQuestionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getQuestionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getQuestionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.isReadyToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.isSyncronizedAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.selectAlternative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Condition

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

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_helper.Condition.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Condition"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_helper.Condition.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Condition"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_helper.Condition.requiredQuestionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mapbox.mapbox_survey_helper.Condition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_helper.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Enum"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_helper.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Enum"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_helper.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.mapbox.mapbox_survey_helper.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.mapbox.mapbox_survey_helper.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mapbox.mapbox_survey_helper.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mapbox.mapbox_survey_helper.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mapbox.mapbox_survey_helper.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Resources and Configuration

### gui.mapbox.mapbox_survey_helper.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.mapbox.mapbox_survey_helper.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.mapbox.mapbox_survey_helper.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.mapbox.mapbox_survey_helper.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mapbox.mapbox_survey_helper.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mapbox.mapbox_survey_helper.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mapbox.mapbox_survey_helper.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mapbox.mapbox_survey_helper.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mapbox.mapbox_survey_helper.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.mapbox.mapbox_survey_helper.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mapbox.mapbox_survey_helper.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.mapbox.mapbox_survey_helper.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.mapbox.mapbox_survey_helper.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.mapbox.mapbox_survey_helper.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mapbox.mapbox_survey_helper.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mapbox.mapbox_survey_helper.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mapbox.mapbox_survey_helper.IQuestion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "clear", 
    "convertAnswers", 
    "getConditions", 
    "getDependedQuestions", 
    "getLinkedQuestionId", 
    "getOptions", 
    "getQuestionId", 
    "getQuestionType", 
    "isMultipleChoice", 
    "isReadyToShow", 
    "isRequired", 
    "isSyncronizedAnswers", 
    "synchronizeAnswers", 
    "updateDependedQuestions", 
    "validateAnswers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.IQuestion.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.IQuestion.convertAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, answers, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.IQuestion.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.IQuestion.getDependedQuestions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.IQuestion.getLinkedQuestionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.IQuestion.getOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.IQuestion.getQuestionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.IQuestion.getQuestionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.IQuestion.isMultipleChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.IQuestion.isReadyToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.IQuestion.isRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.IQuestion.isSyncronizedAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.IQuestion.synchronizeAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.IQuestion.updateDependedQuestions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.IQuestion.validateAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, answers, previousAnswers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.mapbox.mapbox_survey_helper.QuantifierTypes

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

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_helper.QuantifierTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.QuantifierTypes"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_helper.QuantifierTypes.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.QuantifierTypes"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_helper.Question

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_Question__answers", 
    "_Question__conditions", 
    "_Question__dependedQuestions", 
    "_Question__guiParameters", 
    "_Question__isMultiple", 
    "_Question__isRequired", 
    "_Question__linkedParameters", 
    "_Question__questionId", 
    "_Question__surveyGroup", 
    "_mapboxCtrl", 
    "clear", 
    "convertAnswers", 
    "getAnswers", 
    "getConditions", 
    "getDependedQuestions", 
    "getImage", 
    "getLinkedQuestionId", 
    "getPathPrefix", 
    "getQuestionId", 
    "getTitleParameters", 
    "isMultipleChoice", 
    "isReadyToShow", 
    "isRequired", 
    "isUsingIcons", 
    "updateDependedQuestions", 
    "validateAnswers"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.IQuestion"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Question.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Question.convertAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, answers, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Question.getAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Question.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Question.getDependedQuestions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Question.getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Question.getLinkedQuestionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Question.getPathPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

**Additional Topics:** File System and Packages, User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Question.getQuestionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Question.getTitleParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Question.isMultipleChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Question.isReadyToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Question.isRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Question.isUsingIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Question.updateDependedQuestions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.Question.validateAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, answers, oldAnswers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.mapbox.mapbox_survey_helper.QuestionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ALTERNATIVE", 
    "IMAGE", 
    "INTERACTIVE_MAP", 
    "MULTIPLE_CHOICE", 
    "TABLE", 
    "TEXT", 
    "UNDEFINED", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.QuestionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper.QuestionType"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.mapbox.mapbox_survey_helper._ImageQuestion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getQuestionType"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.Question"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper._ImageQuestion.getQuestionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper._ImageQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "convertAnswers", 
    "getQuestionType", 
    "validateAnswers"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.Question"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion.convertAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, answers, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion.getQuestionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion.validateAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, answers, oldAnswers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.mapbox.mapbox_survey_helper._MulptipleChoiceQuestion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getQuestionType"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.Question"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper._MulptipleChoiceQuestion.getQuestionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper._MulptipleChoiceQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper._STR_PATH

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, File System and Packages, User Interface, Resources and Configuration

### gui.mapbox.mapbox_survey_helper._TableQuestion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_TableQuestion__options", 
    "clear", 
    "convertAnswers", 
    "getOptions", 
    "getQuestionType", 
    "validateAnswers"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.Question"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper._TableQuestion.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper._TableQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper._TableQuestion.convertAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, answers, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper._TableQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper._TableQuestion.getOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper._TableQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper._TableQuestion.getQuestionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper._TableQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper._TableQuestion.validateAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, answers, oldAnswers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper._TableQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.mapbox.mapbox_survey_helper._TextQuestion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getQuestionType", 
    "validateAnswers"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.Question"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives

### gui.mapbox.mapbox_survey_helper._TextQuestion.getQuestionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper._TextQuestion"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives

### gui.mapbox.mapbox_survey_helper._TextQuestion.validateAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, answers, oldAnswers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper._TextQuestion"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Security and Validation

### gui.mapbox.mapbox_survey_helper._VehicleQuestion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "convertAnswers", 
    "getQuestionType"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.Question"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.mapbox.mapbox_survey_helper._VehicleQuestion.convertAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, answers, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper._VehicleQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.mapbox.mapbox_survey_helper._VehicleQuestion.getQuestionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_survey_helper._VehicleQuestion"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.mapbox.mapbox_survey_helper._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.mapbox.mapbox_survey_helper.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_helper.findQuestionById

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qId, questions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_survey_helper.getQuestionClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questionType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.mapbox.mapbox_survey_helper.replaceHyphenToUnderscore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.mapbox.mapbox_survey_helper.QuestionType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.QuestionType - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.QuestionType._member_type_ (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._ImageQuestion - **INHERITS** -> gui.mapbox.mapbox_survey_helper.Question (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper._ImageQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper._ImageQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.QuantifierTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.QuantifierTypes - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.QuantifierTypes._member_type_ (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.QuantifierTypes - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.QuantifierTypes.hasValue (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.isEnabled (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.isActive (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.showSurvey (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController - **DECLARES_PROPERTY** -> gui.mapbox.mapbox_survey_helper.IMapboxController.surveyManager (Runtime property descriptor)
- gui.mapbox.mapbox_survey_helper.Question - **INHERITS** -> gui.mapbox.mapbox_survey_helper.IQuestion (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.Question - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Question.isUsingIcons (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Question.getAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Question.getDependedQuestions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Question.isMultipleChoice (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Question.isRequired (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Question.getQuestionId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Question.convertAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Question.updateDependedQuestions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Question.getImage (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Question.getPathPrefix (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Question.getTitleParameters (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Question.clear (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Question.getConditions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Question.isReadyToShow (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Question.getLinkedQuestionId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Question.validateAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.mapbox.mapbox_survey_helper._TableQuestion - **INHERITS** -> gui.mapbox.mapbox_survey_helper.Question (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper._TableQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper._TableQuestion.getOptions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._TableQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper._TableQuestion.clear (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._TableQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper._TableQuestion.convertAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._TableQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper._TableQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._TableQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper._TableQuestion.validateAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._VehicleQuestion - **INHERITS** -> gui.mapbox.mapbox_survey_helper.Question (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper._VehicleQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper._VehicleQuestion.convertAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._VehicleQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper._VehicleQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.mapbox.mapbox_survey_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.mapbox.mapbox_survey_helper.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.Enum - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Enum._member_type_ (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Enum - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Enum._convert (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.IQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IQuestion.isSyncronizedAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IQuestion.isMultipleChoice (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IQuestion.isRequired (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IQuestion.getQuestionId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IQuestion.convertAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IQuestion.getOptions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IQuestion.updateDependedQuestions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IQuestion.synchronizeAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IQuestion.clear (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IQuestion.isReadyToShow (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IQuestion.getConditions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IQuestion.getDependedQuestions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IQuestion.getLinkedQuestionId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.IQuestion.validateAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion - **INHERITS** -> gui.mapbox.mapbox_survey_helper.IQuestion (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.AlternativeQuestion.isSyncronizedAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getAlternatives (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getAlternative (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.AlternativeQuestion.selectAlternative (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getQuestionId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.AlternativeQuestion.isReadyToShow (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getConditions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getDependedQuestions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getLinkedQuestionId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.AlternativeQuestion.clear (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._MulptipleChoiceQuestion - **INHERITS** -> gui.mapbox.mapbox_survey_helper.Question (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper._MulptipleChoiceQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper._MulptipleChoiceQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.mapbox.mapbox_survey_helper - **IMPORTS** -> json (Runtime module namespace reference)
- gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion - **INHERITS** -> gui.mapbox.mapbox_survey_helper.AlternativeQuestion (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion.synchronizeAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion._AlternativeOneManyQuestion__moveCommonAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion._AlternativeOneManyQuestion__findSavedAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion._AlternativeOneManyQuestion__updateAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion - **INHERITS** -> gui.mapbox.mapbox_survey_helper.Question (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion.convertAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion.validateAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._TextQuestion - **INHERITS** -> gui.mapbox.mapbox_survey_helper.Question (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper._TextQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper._TextQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._TextQuestion - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper._TextQuestion.validateAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Condition - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.Condition - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Condition.isValid (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Condition - **DECLARES_METHOD** -> gui.mapbox.mapbox_survey_helper.Condition.clear (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Condition - **DECLARES_PROPERTY** -> gui.mapbox.mapbox_survey_helper.Condition.requiredQuestionId (Runtime property descriptor)