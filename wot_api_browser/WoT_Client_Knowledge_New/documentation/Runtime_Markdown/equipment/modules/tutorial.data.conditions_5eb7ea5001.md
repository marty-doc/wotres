# tutorial.data.conditions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial.data.conditions
- **Objects:** 49
- **Updated:** 2026-12-02 11:23:08

## Objects

### tutorial.data.conditions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/data/conditions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ActiveCondition", 
    "CONDITION_STATE", 
    "CONDITION_TYPE", 
    "ClassCondition", 
    "CompareCondition", 
    "ComplexConditionAnd", 
    "ComplexConditionOr", 
    "ComponentOnSceneCondition", 
    "Condition", 
    "Conditions", 
    "ConnectedItemCondition", 
    "CurrentSceneCondition", 
    "EffectTriggeredCondition", 
    "FlagCondition", 
    "GameItemRelateStateCondition", 
    "GameItemSimpleStateCondition", 
    "GlobalFlagCondition", 
    "HasID", 
    "ServiceCondition", 
    "VarCompareCondition", 
    "VarDefinedCondition", 
    "ViewPresentCondition", 
    "WindowOnSceneCondition", 
    "_ComplexCondition", 
    "_StateValue", 
    "absolute_import", 
    "functools"
  ]
}

### tutorial.data.conditions.ActiveCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.Condition"
  ]
}

### tutorial.data.conditions.CONDITION_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "CREW_HAS_ANY_SKILL", 
    "EQUALS", 
    "GAME_ITEM_RELATE_STATE", 
    "GAME_ITEM_SIMPLE_STATE", 
    "HAS_OPTIONAL_DEVICES", 
    "HAS_REGULAR_CONSUMABLES", 
    "INSTALLED", 
    "IN_INVENTORY", 
    "LEVEL", 
    "MAY_INSTALL", 
    "MONEY_ENOUGH", 
    "PREMIUM", 
    "RANGE", 
    "SELECTED", 
    "UNDEFINED", 
    "UNLOCKED", 
    "XP_ENOUGH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.conditions.CONDITION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BASE_RANGE", 
    "CLASS_CONDITION", 
    "COMPLEX", 
    "COMPONENT_ON_SCENE", 
    "CONDITION_AND", 
    "CONDITION_OR", 
    "CONNECTED_ITEM", 
    "CURRENT_SCENE", 
    "EFFECT_TRIGGERED", 
    "FIRST_CUSTOM", 
    "FLAG", 
    "GAME_ITEM_RELATE_STATE", 
    "GAME_ITEM_SIMPLE_STATE", 
    "GLOBAL_FLAG", 
    "SERVICE", 
    "VAR_COMPARE", 
    "VAR_DEFINED", 
    "VIEW_PRESENT", 
    "WINDOW_ON_SCENE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.conditions.ClassCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getArguments", 
    "getConditionClass"
  ], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

### tutorial.data.conditions.ClassCondition.getArguments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.ClassCondition"
}

### tutorial.data.conditions.ClassCondition.getConditionClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.ClassCondition"
}

### tutorial.data.conditions.CompareCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getCompareID"
  ], 
  "bases": [
    "tutorial.data.conditions.Condition"
  ]
}

### tutorial.data.conditions.CompareCondition.getCompareID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.CompareCondition"
}

### tutorial.data.conditions.ComplexConditionAnd

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions._ComplexCondition"
  ]
}

### tutorial.data.conditions.ComplexConditionOr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions._ComplexCondition"
  ]
}

### tutorial.data.conditions.ComponentOnSceneCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### tutorial.data.conditions.Condition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getBaseState", 
    "isNegativeState", 
    "isPositiveState"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.conditions.Condition.getBaseState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.Condition"
}

### tutorial.data.conditions.Condition.isNegativeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.Condition"
}

### tutorial.data.conditions.Condition.isPositiveState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.Condition"
}

### tutorial.data.conditions.Conditions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_Conditions__unwrapComplexConditions", 
    "appendEitherBlock", 
    "clear", 
    "eitherBlocks", 
    "getUnwrappedConditions"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### tutorial.data.conditions.Conditions._Conditions__unwrapComplexConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (conditions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.Conditions"
}

### tutorial.data.conditions.Conditions.appendEitherBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.Conditions"
}

### tutorial.data.conditions.Conditions.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.Conditions"
}

### tutorial.data.conditions.Conditions.eitherBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.Conditions"
}

### tutorial.data.conditions.Conditions.getUnwrappedConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.Conditions"
}

### tutorial.data.conditions.ConnectedItemCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isShown"
  ], 
  "bases": [
    "tutorial.data.conditions.Condition"
  ]
}

### tutorial.data.conditions.ConnectedItemCondition.isShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.ConnectedItemCondition"
}

### tutorial.data.conditions.CurrentSceneCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

### tutorial.data.conditions.EffectTriggeredCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

**Additional Topics:** Visual Effects

### tutorial.data.conditions.FlagCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

### tutorial.data.conditions.GameItemRelateStateCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getOtherIDs"
  ], 
  "bases": [
    "tutorial.data.conditions.Condition"
  ]
}

### tutorial.data.conditions.GameItemRelateStateCondition.getOtherIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.GameItemRelateStateCondition"
}

### tutorial.data.conditions.GameItemSimpleStateCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.Condition"
  ]
}

### tutorial.data.conditions.GlobalFlagCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

### tutorial.data.conditions.HasID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getID", 
    "getType", 
    "setID"
  ], 
  "bases": [
    "tutorial.data.has_id.IHasID"
  ]
}

### tutorial.data.conditions.HasID.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.HasID"
}

### tutorial.data.conditions.HasID.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.HasID"
}

### tutorial.data.conditions.HasID.setID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.HasID"
}

### tutorial.data.conditions.ServiceCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getServiceClass"
  ], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

### tutorial.data.conditions.ServiceCondition.getServiceClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.ServiceCondition"
}

### tutorial.data.conditions.VarCompareCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.CompareCondition"
  ]
}

### tutorial.data.conditions.VarDefinedCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

### tutorial.data.conditions.ViewPresentCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getLayer", 
    "getViewAlias"
  ], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

**Additional Topics:** User Interface

### tutorial.data.conditions.ViewPresentCondition.getLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.ViewPresentCondition"
}

**Additional Topics:** User Interface

### tutorial.data.conditions.ViewPresentCondition.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions.ViewPresentCondition"
}

**Additional Topics:** User Interface

### tutorial.data.conditions.WindowOnSceneCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.conditions.ActiveCondition"
  ]
}

**Additional Topics:** User Interface

### tutorial.data.conditions._ComplexCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getConditionList"
  ], 
  "bases": [
    "tutorial.data.conditions.Condition"
  ]
}

### tutorial.data.conditions._ComplexCondition.getConditionList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.conditions._ComplexCondition"
}

### tutorial.data.conditions._StateValue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "base", 
    "negative", 
    "positive", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.conditions._StateValue.base

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.conditions._StateValue"
}

### tutorial.data.conditions._StateValue.negative

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.conditions._StateValue"
}

### tutorial.data.conditions._StateValue.positive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.conditions._StateValue"
}

## Relationships

- tutorial.data.conditions.HasID - **INHERITS** -> tutorial.data.has_id.IHasID (Runtime class __bases__)
- tutorial.data.conditions.HasID - **DECLARES_METHOD** -> tutorial.data.conditions.HasID.setID (Runtime class dictionary)
- tutorial.data.conditions.HasID - **DECLARES_METHOD** -> tutorial.data.conditions.HasID.getType (Runtime class dictionary)
- tutorial.data.conditions.HasID - **DECLARES_METHOD** -> tutorial.data.conditions.HasID.getID (Runtime class dictionary)
- tutorial.data.conditions.GameItemRelateStateCondition - **INHERITS** -> tutorial.data.conditions.Condition (Runtime class __bases__)
- tutorial.data.conditions.GameItemRelateStateCondition - **DECLARES_METHOD** -> tutorial.data.conditions.GameItemRelateStateCondition.getOtherIDs (Runtime class dictionary)
- tutorial.data.conditions.CurrentSceneCondition - **INHERITS** -> tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.ComplexConditionOr - **INHERITS** -> tutorial.data.conditions._ComplexCondition (Runtime class __bases__)
- tutorial.data.conditions.CONDITION_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.data.conditions.GameItemSimpleStateCondition - **INHERITS** -> tutorial.data.conditions.Condition (Runtime class __bases__)
- tutorial.data.conditions.ClassCondition - **INHERITS** -> tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.ClassCondition - **DECLARES_METHOD** -> tutorial.data.conditions.ClassCondition.getConditionClass (Runtime class dictionary)
- tutorial.data.conditions.ClassCondition - **DECLARES_METHOD** -> tutorial.data.conditions.ClassCondition.getArguments (Runtime class dictionary)
- tutorial.data.conditions.CONDITION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.data.conditions.Conditions - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- tutorial.data.conditions.Conditions - **DECLARES_METHOD** -> tutorial.data.conditions.Conditions.eitherBlocks (Runtime class dictionary)
- tutorial.data.conditions.Conditions - **DECLARES_METHOD** -> tutorial.data.conditions.Conditions._Conditions__unwrapComplexConditions (Runtime class dictionary)
- tutorial.data.conditions.Conditions - **DECLARES_METHOD** -> tutorial.data.conditions.Conditions.clear (Runtime class dictionary)
- tutorial.data.conditions.Conditions - **DECLARES_METHOD** -> tutorial.data.conditions.Conditions.appendEitherBlock (Runtime class dictionary)
- tutorial.data.conditions.Conditions - **DECLARES_METHOD** -> tutorial.data.conditions.Conditions.getUnwrappedConditions (Runtime class dictionary)
- tutorial.data.conditions._ComplexCondition - **INHERITS** -> tutorial.data.conditions.Condition (Runtime class __bases__)
- tutorial.data.conditions._ComplexCondition - **DECLARES_METHOD** -> tutorial.data.conditions._ComplexCondition.getConditionList (Runtime class dictionary)
- tutorial.data.conditions.CompareCondition - **INHERITS** -> tutorial.data.conditions.Condition (Runtime class __bases__)
- tutorial.data.conditions.CompareCondition - **DECLARES_METHOD** -> tutorial.data.conditions.CompareCondition.getCompareID (Runtime class dictionary)
- tutorial.data.conditions.ActiveCondition - **INHERITS** -> tutorial.data.conditions.Condition (Runtime class __bases__)
- tutorial.data.conditions.ComponentOnSceneCondition - **INHERITS** -> tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.GlobalFlagCondition - **INHERITS** -> tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.ConnectedItemCondition - **INHERITS** -> tutorial.data.conditions.Condition (Runtime class __bases__)
- tutorial.data.conditions.ConnectedItemCondition - **DECLARES_METHOD** -> tutorial.data.conditions.ConnectedItemCondition.isShown (Runtime class dictionary)
- tutorial.data.conditions.ComplexConditionAnd - **INHERITS** -> tutorial.data.conditions._ComplexCondition (Runtime class __bases__)
- tutorial.data.conditions.ServiceCondition - **INHERITS** -> tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.ServiceCondition - **DECLARES_METHOD** -> tutorial.data.conditions.ServiceCondition.getServiceClass (Runtime class dictionary)
- tutorial.data.conditions.WindowOnSceneCondition - **INHERITS** -> tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions._StateValue - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.data.conditions._StateValue - **DECLARES_PROPERTY** -> tutorial.data.conditions._StateValue.positive (Runtime property descriptor)
- tutorial.data.conditions._StateValue - **DECLARES_PROPERTY** -> tutorial.data.conditions._StateValue.negative (Runtime property descriptor)
- tutorial.data.conditions._StateValue - **DECLARES_PROPERTY** -> tutorial.data.conditions._StateValue.base (Runtime property descriptor)
- tutorial.data.conditions.FlagCondition - **INHERITS** -> tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.VarDefinedCondition - **INHERITS** -> tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.ViewPresentCondition - **INHERITS** -> tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.ViewPresentCondition - **DECLARES_METHOD** -> tutorial.data.conditions.ViewPresentCondition.getViewAlias (Runtime class dictionary)
- tutorial.data.conditions.ViewPresentCondition - **DECLARES_METHOD** -> tutorial.data.conditions.ViewPresentCondition.getLayer (Runtime class dictionary)
- tutorial.data.conditions.VarCompareCondition - **INHERITS** -> tutorial.data.conditions.CompareCondition (Runtime class __bases__)
- tutorial.data.conditions.EffectTriggeredCondition - **INHERITS** -> tutorial.data.conditions.ActiveCondition (Runtime class __bases__)
- tutorial.data.conditions.Condition - **INHERITS** -> tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.conditions.Condition - **DECLARES_METHOD** -> tutorial.data.conditions.Condition.isNegativeState (Runtime class dictionary)
- tutorial.data.conditions.Condition - **DECLARES_METHOD** -> tutorial.data.conditions.Condition.isPositiveState (Runtime class dictionary)
- tutorial.data.conditions.Condition - **DECLARES_METHOD** -> tutorial.data.conditions.Condition.getBaseState (Runtime class dictionary)
- tutorial.data.conditions - **IMPORTS** -> functools (Runtime module namespace reference)