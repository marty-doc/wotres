# tutorial.control.functional

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial.control.functional
- **Objects:** 198
- **Updated:** 2026-12-02 11:23:07

## Objects

### tutorial.control.functional

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/control/functional.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 72, 
  "attribute_names": [
    "CONDITION_TYPE", 
    "Event", 
    "FunctionalActivateEffect", 
    "FunctionalChapterContext", 
    "FunctionalClassCondition", 
    "FunctionalClearScene", 
    "FunctionalCloseViewEffect", 
    "FunctionalComplexConditionAnd", 
    "FunctionalComplexConditionOr", 
    "FunctionalComponentOnSceneCondition", 
    "FunctionalCondition", 
    "FunctionalConditions", 
    "FunctionalConnectedItemCondition", 
    "FunctionalCurrentSceneCondition", 
    "FunctionalDeactivateEffect", 
    "FunctionalEffect", 
    "FunctionalEffectTriggeredCondition", 
    "FunctionalEffectsGroup", 
    "FunctionalFlagCondition", 
    "FunctionalGameItemRelateStateCondition", 
    "FunctionalGameItemSimpleStateCondition", 
    "FunctionalGlobalActivateEffect", 
    "FunctionalGlobalDeactivateEffect", 
    "FunctionalGlobalFlagCondition", 
    "FunctionalGuiCommandEffect", 
    "FunctionalPlayAnimationEffect", 
    "FunctionalPlaySoundEffect", 
    "FunctionalRefuseTrainingEffect", 
    "FunctionalRemoveAction", 
    "FunctionalRunTriggerEffect", 
    "FunctionalScene", 
    "FunctionalSelectVehicleByCDEffect", 
    "FunctionalServiceCondition", 
    "FunctionalSetAction", 
    "FunctionalSetAllowedToFightEffect", 
    "FunctionalSetGuiItemCriteria", 
    "FunctionalSetGuiItemPropertiesEffect", 
    "FunctionalSetGuiItemViewCriteria", 
    "FunctionalSetVarAction", 
    "FunctionalShowDialogEffect", 
    "FunctionalShowWindowEffect", 
    "FunctionalVarCompareCondition", 
    "FunctionalVarDefinedCondition", 
    "FunctionalVarSet", 
    "FunctionalViewPresentCondition", 
    "FunctionalWindowOnSceneCondition", 
    "GUI_EFFECT_NAME", 
    "GlobalStorage", 
    "GoToSceneEffect", 
    "IItemsCache", 
    "ISettingsCore", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "POP_UP_CRITERIA", 
    "TutorialProxyHolder", 
    "_SUPPORTED_CONDITIONS", 
    "_areAllConditionsOk", 
    "_var_search", 
    "absolute_import", 
    "chapter", 
    "dependency", 
    "g_currentVehicle", 
    "game_vars", 
    "lfilter", 
    "prebattleControl", 
    "re"
  ]
}

### tutorial.control.functional.CONDITION_TYPE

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

### tutorial.control.functional.FunctionalActivateEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalActivateEffect.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalActivateEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalChapterContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_updateGlobalRuntimeEffects", 
    "clear", 
    "getAction", 
    "invalidate", 
    "isAllowedToFight", 
    "onItemLost", 
    "onStartLongEffect", 
    "removeAction", 
    "setAction", 
    "setAllowedToFight", 
    "updatePostScene", 
    "updatePreScene"
  ], 
  "bases": [
    "tutorial.control.TutorialProxyHolder"
  ]
}

**Additional Topics:** Localization and Text

### tutorial.control.functional.FunctionalChapterContext._updateGlobalRuntimeEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPostScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext"
}

**Additional Topics:** Visual Effects, Localization and Text

### tutorial.control.functional.FunctionalChapterContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext"
}

**Additional Topics:** Localization and Text

### tutorial.control.functional.FunctionalChapterContext.getAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext"
}

**Additional Topics:** Localization and Text

### tutorial.control.functional.FunctionalChapterContext.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext"
}

**Additional Topics:** Localization and Text, Security and Validation

### tutorial.control.functional.FunctionalChapterContext.isAllowedToFight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext"
}

**Additional Topics:** Localization and Text

### tutorial.control.functional.FunctionalChapterContext.onItemLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext"
}

**Additional Topics:** Localization and Text

### tutorial.control.functional.FunctionalChapterContext.onStartLongEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext"
}

**Additional Topics:** Visual Effects, Localization and Text

### tutorial.control.functional.FunctionalChapterContext.removeAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext"
}

**Additional Topics:** Localization and Text

### tutorial.control.functional.FunctionalChapterContext.setAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext"
}

**Additional Topics:** Localization and Text

### tutorial.control.functional.FunctionalChapterContext.setAllowedToFight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, allowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext"
}

**Additional Topics:** Localization and Text

### tutorial.control.functional.FunctionalChapterContext.updatePostScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext"
}

**Additional Topics:** Localization and Text

### tutorial.control.functional.FunctionalChapterContext.updatePreScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalChapterContext"
}

**Additional Topics:** Localization and Text

### tutorial.control.functional.FunctionalClassCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalClassCondition.isConditionOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalClassCondition"
}

### tutorial.control.functional.FunctionalClearScene

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalClearScene.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalClearScene"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalCloseViewEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

**Additional Topics:** Visual Effects, User Interface

### tutorial.control.functional.FunctionalCloseViewEffect.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalCloseViewEffect"
}

**Additional Topics:** Visual Effects, User Interface

### tutorial.control.functional.FunctionalComplexConditionAnd

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalComplexConditionAnd.isConditionOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalComplexConditionAnd"
}

### tutorial.control.functional.FunctionalComplexConditionOr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalComplexConditionOr.isConditionOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalComplexConditionOr"
}

### tutorial.control.functional.FunctionalComponentOnSceneCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### tutorial.control.functional.FunctionalComponentOnSceneCondition.isConditionOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalComponentOnSceneCondition"
}

**Additional Topics:** Entities and Components, User Interface

### tutorial.control.functional.FunctionalCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.TutorialProxyHolder"
  ]
}

### tutorial.control.functional.FunctionalCondition.isConditionOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalCondition"
}

### tutorial.control.functional.FunctionalConditions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "allConditionsOk", 
    "evaluateWithAND", 
    "evaluateWithOR", 
    "isConditionActive"
  ], 
  "bases": [
    "tutorial.control.TutorialProxyHolder"
  ]
}

### tutorial.control.functional.FunctionalConditions.allConditionsOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalConditions"
}

### tutorial.control.functional.FunctionalConditions.evaluateWithAND

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalConditions"
}

### tutorial.control.functional.FunctionalConditions.evaluateWithOR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalConditions"
}

### tutorial.control.functional.FunctionalConditions.isConditionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalConditions"
}

### tutorial.control.functional.FunctionalConnectedItemCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FunctionalConnectedItemCondition__settingsCore", 
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalConnectedItemCondition.isConditionOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalConnectedItemCondition"
}

### tutorial.control.functional.FunctionalCurrentSceneCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalCurrentSceneCondition.isConditionOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalCurrentSceneCondition"
}

### tutorial.control.functional.FunctionalDeactivateEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalDeactivateEffect.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalDeactivateEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "getEffect", 
    "getTarget", 
    "getTargetID", 
    "isAllConditionsOK", 
    "isGlobal", 
    "isInstantaneous", 
    "isStillRunning", 
    "setGlobal", 
    "stop", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.TutorialProxyHolder"
  ]
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalEffect.getEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalEffect.getTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalEffect.getTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalEffect.isAllConditionsOK

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalEffect.isGlobal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalEffect.isInstantaneous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalEffect.isStillRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalEffect.setGlobal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isGlobal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalEffect.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalEffect.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalEffectTriggeredCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalEffectTriggeredCondition.isConditionOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalEffectTriggeredCondition"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalEffectsGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalEffectsGroup.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalEffectsGroup"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalFlagCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalFlagCondition.isConditionOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalFlagCondition"
}

### tutorial.control.functional.FunctionalGameItemRelateStateCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalGameItemRelateStateCondition.isConditionOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalGameItemRelateStateCondition"
}

### tutorial.control.functional.FunctionalGameItemSimpleStateCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalGameItemSimpleStateCondition.isConditionOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalGameItemSimpleStateCondition"
}

### tutorial.control.functional.FunctionalGlobalActivateEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalGlobalActivateEffect.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalGlobalActivateEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalGlobalDeactivateEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalGlobalDeactivateEffect.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalGlobalDeactivateEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalGlobalFlagCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalGlobalFlagCondition.isConditionOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalGlobalFlagCondition"
}

### tutorial.control.functional.FunctionalGuiCommandEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalGuiCommandEffect.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalGuiCommandEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalPlayAnimationEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_args", 
    "isInstantaneous", 
    "isStillRunning", 
    "stop", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

**Additional Topics:** Animation, Visual Effects

### tutorial.control.functional.FunctionalPlayAnimationEffect._args

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.FunctionalPlayAnimationEffect"
}

**Additional Topics:** Animation, Visual Effects

### tutorial.control.functional.FunctionalPlayAnimationEffect.isInstantaneous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalPlayAnimationEffect"
}

**Additional Topics:** Animation, Visual Effects

### tutorial.control.functional.FunctionalPlayAnimationEffect.isStillRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalPlayAnimationEffect"
}

**Additional Topics:** Animation, Visual Effects

### tutorial.control.functional.FunctionalPlayAnimationEffect.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalPlayAnimationEffect"
}

**Additional Topics:** Animation, Visual Effects

### tutorial.control.functional.FunctionalPlayAnimationEffect.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalPlayAnimationEffect"
}

**Additional Topics:** Animation, Visual Effects

### tutorial.control.functional.FunctionalPlaySoundEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "itemsCache", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

**Additional Topics:** Sound and Audio, Visual Effects

### tutorial.control.functional.FunctionalPlaySoundEffect.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalPlaySoundEffect"
}

**Additional Topics:** Sound and Audio, Visual Effects

### tutorial.control.functional.FunctionalRefuseTrainingEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isInstantaneous", 
    "isStillRunning", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects

### tutorial.control.functional.FunctionalRefuseTrainingEffect.isInstantaneous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalRefuseTrainingEffect"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects

### tutorial.control.functional.FunctionalRefuseTrainingEffect.isStillRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalRefuseTrainingEffect"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects

### tutorial.control.functional.FunctionalRefuseTrainingEffect.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalRefuseTrainingEffect"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects

### tutorial.control.functional.FunctionalRemoveAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalRemoveAction.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalRemoveAction"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalRunTriggerEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTarget", 
    "isInstantaneous", 
    "isStillRunning", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalRunTriggerEffect.getTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalRunTriggerEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalRunTriggerEffect.isInstantaneous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalRunTriggerEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalRunTriggerEffect.isStillRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalRunTriggerEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalRunTriggerEffect.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalRunTriggerEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalScene

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_updateScene", 
    "addItemOnScene", 
    "enter", 
    "getAction", 
    "invalidate", 
    "leave", 
    "reload", 
    "removeAction", 
    "removeItemFromScene", 
    "setAction", 
    "setActions", 
    "update"
  ], 
  "bases": [
    "tutorial.control.TutorialProxyHolder"
  ]
}

### tutorial.control.functional.FunctionalScene._updateScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalScene"
}

### tutorial.control.functional.FunctionalScene.addItemOnScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalScene"
}

### tutorial.control.functional.FunctionalScene.enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalScene"
}

### tutorial.control.functional.FunctionalScene.getAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalScene"
}

### tutorial.control.functional.FunctionalScene.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalScene"
}

**Additional Topics:** Security and Validation

### tutorial.control.functional.FunctionalScene.leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalScene"
}

### tutorial.control.functional.FunctionalScene.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalScene"
}

### tutorial.control.functional.FunctionalScene.removeAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalScene"
}

### tutorial.control.functional.FunctionalScene.removeItemFromScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalScene"
}

### tutorial.control.functional.FunctionalScene.setAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalScene"
}

### tutorial.control.functional.FunctionalScene.setActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalScene"
}

### tutorial.control.functional.FunctionalScene.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalScene"
}

### tutorial.control.functional.FunctionalSelectVehicleByCDEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_FunctionalSelectVehicleByCDEffect__doTrigger", 
    "isInstantaneous", 
    "isStillRunning", 
    "itemsCache", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

**Additional Topics:** Visual Effects, Vehicles

### tutorial.control.functional.FunctionalSelectVehicleByCDEffect._FunctionalSelectVehicleByCDEffect__doTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalSelectVehicleByCDEffect"
}

**Additional Topics:** Visual Effects, Vehicles

### tutorial.control.functional.FunctionalSelectVehicleByCDEffect.isInstantaneous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalSelectVehicleByCDEffect"
}

**Additional Topics:** Visual Effects, Vehicles

### tutorial.control.functional.FunctionalSelectVehicleByCDEffect.isStillRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalSelectVehicleByCDEffect"
}

**Additional Topics:** Visual Effects, Vehicles

### tutorial.control.functional.FunctionalSelectVehicleByCDEffect.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalSelectVehicleByCDEffect"
}

**Additional Topics:** Visual Effects, Vehicles

### tutorial.control.functional.FunctionalServiceCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalServiceCondition.isConditionOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalServiceCondition"
}

### tutorial.control.functional.FunctionalSetAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalSetAction.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalSetAction"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalSetAllowedToFightEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalSetAllowedToFightEffect.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalSetAllowedToFightEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalSetGuiItemCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_playEffect", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalSetGuiItemCriteria._playEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalSetGuiItemCriteria"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalSetGuiItemCriteria.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalSetGuiItemCriteria"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalSetGuiItemPropertiesEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalSetGuiItemPropertiesEffect.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalSetGuiItemPropertiesEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalSetGuiItemViewCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_playEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalSetGuiItemCriteria"
  ]
}

**Additional Topics:** User Interface

### tutorial.control.functional.FunctionalSetGuiItemViewCriteria._playEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalSetGuiItemViewCriteria"
}

**Additional Topics:** Visual Effects, User Interface

### tutorial.control.functional.FunctionalSetVarAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

### tutorial.control.functional.FunctionalSetVarAction.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalSetVarAction"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.FunctionalShowDialogEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isInstantaneous", 
    "isStillRunning", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

**Additional Topics:** Visual Effects, User Interface

### tutorial.control.functional.FunctionalShowDialogEffect.isInstantaneous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalShowDialogEffect"
}

**Additional Topics:** Visual Effects, User Interface

### tutorial.control.functional.FunctionalShowDialogEffect.isStillRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalShowDialogEffect"
}

**Additional Topics:** Visual Effects, User Interface

### tutorial.control.functional.FunctionalShowDialogEffect.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalShowDialogEffect"
}

**Additional Topics:** Visual Effects, User Interface

### tutorial.control.functional.FunctionalShowWindowEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_setActions", 
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

**Additional Topics:** Visual Effects, User Interface

### tutorial.control.functional.FunctionalShowWindowEffect._setActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalShowWindowEffect"
}

**Additional Topics:** Visual Effects, User Interface

### tutorial.control.functional.FunctionalShowWindowEffect.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalShowWindowEffect"
}

**Additional Topics:** Visual Effects, User Interface

### tutorial.control.functional.FunctionalVarCompareCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalVarCompareCondition.isConditionOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalVarCompareCondition"
}

### tutorial.control.functional.FunctionalVarDefinedCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

### tutorial.control.functional.FunctionalVarDefinedCondition.isConditionOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalVarDefinedCondition"
}

### tutorial.control.functional.FunctionalVarSet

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

### tutorial.control.functional.FunctionalVarSet.getFirstActual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalVarSet"
}

### tutorial.control.functional.FunctionalViewPresentCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

**Additional Topics:** User Interface

### tutorial.control.functional.FunctionalViewPresentCondition.isConditionOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalViewPresentCondition"
}

**Additional Topics:** User Interface

### tutorial.control.functional.FunctionalWindowOnSceneCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isConditionOk"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalCondition"
  ]
}

**Additional Topics:** User Interface

### tutorial.control.functional.FunctionalWindowOnSceneCondition.isConditionOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.FunctionalWindowOnSceneCondition"
}

**Additional Topics:** User Interface

### tutorial.control.functional.GUI_EFFECT_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "PLAY_ANIMATION", 
    "SET_CRITERIA", 
    "SET_ITEM_PROPS", 
    "SET_TRIGGER", 
    "SET_VIEW_CRITERIA", 
    "SHOW_DIALOG", 
    "SHOW_HINT", 
    "SHOW_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.GlobalStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_GlobalStorage__default", 
    "_GlobalStorage__storage", 
    "all", 
    "attribute", 
    "clearFlags", 
    "getValue", 
    "onSetValue", 
    "setFlags", 
    "setValue", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.functional.GlobalStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.GlobalStorage"
}

### tutorial.control.functional.GlobalStorage.clearFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.GlobalStorage"
}

### tutorial.control.functional.GlobalStorage.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, attribute)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.GlobalStorage"
}

### tutorial.control.functional.GlobalStorage.onSetValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.GlobalStorage"
}

### tutorial.control.functional.GlobalStorage.setFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.GlobalStorage"
}

### tutorial.control.functional.GlobalStorage.setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.GlobalStorage"
}

### tutorial.control.functional.GlobalStorage.value

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.GlobalStorage"
}

### tutorial.control.functional.GoToSceneEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "triggerEffect"
  ], 
  "bases": [
    "tutorial.control.functional.FunctionalEffect"
  ]
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.GoToSceneEffect.triggerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.GoToSceneEffect"
}

**Additional Topics:** Visual Effects

### tutorial.control.functional.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### tutorial.control.functional.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.IItemsCache"
}

**Additional Topics:** Vehicles

### tutorial.control.functional.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.IItemsCache"
}

### tutorial.control.functional.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.IItemsCache"
}

### tutorial.control.functional.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.IItemsCache"
}

### tutorial.control.functional.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.IItemsCache"
}

### tutorial.control.functional.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.IItemsCache"
}

### tutorial.control.functional.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.IItemsCache"
}

**Additional Topics:** Client-Server Communication

### tutorial.control.functional.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.functional.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.control.functional.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### tutorial.control.functional.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tutorial.control.functional.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.functional.TutorialProxyHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_bonuses", 
    "_cache", 
    "_ctrlFactory", 
    "_data", 
    "_descriptor", 
    "_funcChapterCtx", 
    "_funcScene", 
    "_gui", 
    "_sound", 
    "_tutorial"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.functional.TutorialProxyHolder._bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

### tutorial.control.functional.TutorialProxyHolder._cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

### tutorial.control.functional.TutorialProxyHolder._ctrlFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

### tutorial.control.functional.TutorialProxyHolder._data

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

### tutorial.control.functional.TutorialProxyHolder._descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### tutorial.control.functional.TutorialProxyHolder._funcChapterCtx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

### tutorial.control.functional.TutorialProxyHolder._funcScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

### tutorial.control.functional.TutorialProxyHolder._gui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

### tutorial.control.functional.TutorialProxyHolder._sound

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.functional.TutorialProxyHolder"
}

**Additional Topics:** Sound and Audio

### tutorial.control.functional._areAllConditionsOk

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tutorial.control.functional.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Vehicles

### tutorial.control.functional.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tutorial.control.functional.prebattleControl

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Logic

## Relationships

- tutorial.control.functional.FunctionalCondition - **INHERITS** -> tutorial.control.TutorialProxyHolder (Runtime class __bases__)
- tutorial.control.functional.FunctionalCondition - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalVarSet - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.functional.FunctionalVarSet - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalVarSet.getFirstActual (Runtime class dictionary)
- tutorial.control.functional.FunctionalSetGuiItemPropertiesEffect - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalSetGuiItemPropertiesEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalSetGuiItemPropertiesEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- tutorial.control.functional.FunctionalSetGuiItemCriteria - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalSetGuiItemCriteria - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalSetGuiItemCriteria._playEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalSetGuiItemCriteria - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalSetGuiItemCriteria.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.GlobalStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.functional.GlobalStorage - **DECLARES_METHOD** -> tutorial.control.functional.GlobalStorage.all (Runtime class dictionary)
- tutorial.control.functional.GlobalStorage - **DECLARES_METHOD** -> tutorial.control.functional.GlobalStorage.setValue (Runtime class dictionary)
- tutorial.control.functional.GlobalStorage - **DECLARES_METHOD** -> tutorial.control.functional.GlobalStorage.clearFlags (Runtime class dictionary)
- tutorial.control.functional.GlobalStorage - **DECLARES_METHOD** -> tutorial.control.functional.GlobalStorage.value (Runtime class dictionary)
- tutorial.control.functional.GlobalStorage - **DECLARES_METHOD** -> tutorial.control.functional.GlobalStorage.getValue (Runtime class dictionary)
- tutorial.control.functional.GlobalStorage - **DECLARES_METHOD** -> tutorial.control.functional.GlobalStorage.onSetValue (Runtime class dictionary)
- tutorial.control.functional.GlobalStorage - **DECLARES_METHOD** -> tutorial.control.functional.GlobalStorage.setFlags (Runtime class dictionary)
- tutorial.control.functional.FunctionalGlobalFlagCondition - **INHERITS** -> tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalGlobalFlagCondition - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalGlobalFlagCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalClearScene - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalClearScene - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalClearScene.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalGameItemSimpleStateCondition - **INHERITS** -> tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalGameItemSimpleStateCondition - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalGameItemSimpleStateCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalCloseViewEffect - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalCloseViewEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalCloseViewEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalServiceCondition - **INHERITS** -> tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalServiceCondition - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalServiceCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.CONDITION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.functional.FunctionalScene - **INHERITS** -> tutorial.control.TutorialProxyHolder (Runtime class __bases__)
- tutorial.control.functional.FunctionalScene - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalScene.removeItemFromScene (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalScene.invalidate (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalScene.getAction (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalScene.addItemOnScene (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalScene.setAction (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalScene.update (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalScene.leave (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalScene.reload (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalScene.setActions (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalScene.enter (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalScene.removeAction (Runtime class dictionary)
- tutorial.control.functional.FunctionalScene - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalScene._updateScene (Runtime class dictionary)
- tutorial.control.functional.FunctionalSetGuiItemViewCriteria - **INHERITS** -> tutorial.control.functional.FunctionalSetGuiItemCriteria (Runtime class __bases__)
- tutorial.control.functional.FunctionalSetGuiItemViewCriteria - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalSetGuiItemViewCriteria._playEffect (Runtime class dictionary)
- tutorial.control.functional - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- tutorial.control.functional.FunctionalGlobalActivateEffect - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalGlobalActivateEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalGlobalActivateEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalRefuseTrainingEffect - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalRefuseTrainingEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalRefuseTrainingEffect.isInstantaneous (Runtime class dictionary)
- tutorial.control.functional.FunctionalRefuseTrainingEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalRefuseTrainingEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalRefuseTrainingEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalRefuseTrainingEffect.isStillRunning (Runtime class dictionary)
- tutorial.control.functional.FunctionalConditions - **INHERITS** -> tutorial.control.TutorialProxyHolder (Runtime class __bases__)
- tutorial.control.functional.FunctionalConditions - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalConditions.evaluateWithOR (Runtime class dictionary)
- tutorial.control.functional.FunctionalConditions - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalConditions.allConditionsOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalConditions - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalConditions.evaluateWithAND (Runtime class dictionary)
- tutorial.control.functional.FunctionalConditions - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalConditions.isConditionActive (Runtime class dictionary)
- tutorial.control.functional.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.functional.FunctionalWindowOnSceneCondition - **INHERITS** -> tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalWindowOnSceneCondition - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalWindowOnSceneCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect - **INHERITS** -> tutorial.control.TutorialProxyHolder (Runtime class __bases__)
- tutorial.control.functional.FunctionalEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalEffect.setGlobal (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalEffect.isInstantaneous (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalEffect.stop (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalEffect.isGlobal (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalEffect.getTarget (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalEffect.isStillRunning (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalEffect.getTargetID (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalEffect.isAllConditionsOK (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalEffect.getEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalClassCondition - **INHERITS** -> tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalClassCondition - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalClassCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional - **IMPORTS** -> re (Runtime module namespace reference)
- tutorial.control.functional.FunctionalEffectsGroup - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalEffectsGroup - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalEffectsGroup.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalActivateEffect - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalActivateEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalActivateEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalVarCompareCondition - **INHERITS** -> tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalVarCompareCondition - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalVarCompareCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalSetAllowedToFightEffect - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalSetAllowedToFightEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalSetAllowedToFightEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalGuiCommandEffect - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalGuiCommandEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalGuiCommandEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.TutorialProxyHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.functional.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.functional.TutorialProxyHolder._bonuses (Runtime property descriptor)
- tutorial.control.functional.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.functional.TutorialProxyHolder._funcScene (Runtime property descriptor)
- tutorial.control.functional.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.functional.TutorialProxyHolder._ctrlFactory (Runtime property descriptor)
- tutorial.control.functional.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.functional.TutorialProxyHolder._sound (Runtime property descriptor)
- tutorial.control.functional.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.functional.TutorialProxyHolder._descriptor (Runtime property descriptor)
- tutorial.control.functional.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.functional.TutorialProxyHolder._funcChapterCtx (Runtime property descriptor)
- tutorial.control.functional.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.functional.TutorialProxyHolder._cache (Runtime property descriptor)
- tutorial.control.functional.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.functional.TutorialProxyHolder._data (Runtime property descriptor)
- tutorial.control.functional.TutorialProxyHolder - **DECLARES_PROPERTY** -> tutorial.control.functional.TutorialProxyHolder._gui (Runtime property descriptor)
- tutorial.control.functional.FunctionalPlaySoundEffect - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalPlaySoundEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalPlaySoundEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalGameItemRelateStateCondition - **INHERITS** -> tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalGameItemRelateStateCondition - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalGameItemRelateStateCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.GUI_EFFECT_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.functional.GoToSceneEffect - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.GoToSceneEffect - **DECLARES_METHOD** -> tutorial.control.functional.GoToSceneEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalFlagCondition - **INHERITS** -> tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalFlagCondition - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalFlagCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalRunTriggerEffect - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalRunTriggerEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalRunTriggerEffect.isInstantaneous (Runtime class dictionary)
- tutorial.control.functional.FunctionalRunTriggerEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalRunTriggerEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalRunTriggerEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalRunTriggerEffect.getTarget (Runtime class dictionary)
- tutorial.control.functional.FunctionalRunTriggerEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalRunTriggerEffect.isStillRunning (Runtime class dictionary)
- tutorial.control.functional.FunctionalSelectVehicleByCDEffect - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalSelectVehicleByCDEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalSelectVehicleByCDEffect._FunctionalSelectVehicleByCDEffect__doTrigger (Runtime class dictionary)
- tutorial.control.functional.FunctionalSelectVehicleByCDEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalSelectVehicleByCDEffect.isStillRunning (Runtime class dictionary)
- tutorial.control.functional.FunctionalSelectVehicleByCDEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalSelectVehicleByCDEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalSelectVehicleByCDEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalSelectVehicleByCDEffect.isInstantaneous (Runtime class dictionary)
- tutorial.control.functional.FunctionalSetVarAction - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalSetVarAction - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalSetVarAction.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalShowWindowEffect - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalShowWindowEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalShowWindowEffect._setActions (Runtime class dictionary)
- tutorial.control.functional.FunctionalShowWindowEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalShowWindowEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- tutorial.control.functional.IItemsCache - **DECLARES_PROPERTY** -> tutorial.control.functional.IItemsCache.waitForSync (Runtime property descriptor)
- tutorial.control.functional.IItemsCache - **DECLARES_PROPERTY** -> tutorial.control.functional.IItemsCache.items (Runtime property descriptor)
- tutorial.control.functional.IItemsCache - **DECLARES_PROPERTY** -> tutorial.control.functional.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- tutorial.control.functional.IItemsCache - **DECLARES_METHOD** -> tutorial.control.functional.IItemsCache.update (Runtime class dictionary)
- tutorial.control.functional.IItemsCache - **DECLARES_METHOD** -> tutorial.control.functional.IItemsCache.fini (Runtime class dictionary)
- tutorial.control.functional.IItemsCache - **DECLARES_METHOD** -> tutorial.control.functional.IItemsCache.init (Runtime class dictionary)
- tutorial.control.functional.IItemsCache - **DECLARES_METHOD** -> tutorial.control.functional.IItemsCache.onDisconnected (Runtime class dictionary)
- tutorial.control.functional.FunctionalPlayAnimationEffect - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalPlayAnimationEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalPlayAnimationEffect.isInstantaneous (Runtime class dictionary)
- tutorial.control.functional.FunctionalPlayAnimationEffect - **DECLARES_PROPERTY** -> tutorial.control.functional.FunctionalPlayAnimationEffect._args (Runtime property descriptor)
- tutorial.control.functional.FunctionalPlayAnimationEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalPlayAnimationEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalPlayAnimationEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalPlayAnimationEffect.stop (Runtime class dictionary)
- tutorial.control.functional.FunctionalPlayAnimationEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalPlayAnimationEffect.isStillRunning (Runtime class dictionary)
- tutorial.control.functional.FunctionalSetAction - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalSetAction - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalSetAction.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalEffectTriggeredCondition - **INHERITS** -> tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalEffectTriggeredCondition - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalEffectTriggeredCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.functional.ISettingsCore - **DECLARES_METHOD** -> tutorial.control.functional.ISettingsCore.clearStorages (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore - **DECLARES_PROPERTY** -> tutorial.control.functional.ISettingsCore.isReady (Runtime property descriptor)
- tutorial.control.functional.ISettingsCore - **DECLARES_METHOD** -> tutorial.control.functional.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore - **DECLARES_METHOD** -> tutorial.control.functional.ISettingsCore.revertSettings (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore - **DECLARES_METHOD** -> tutorial.control.functional.ISettingsCore.applySetting (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore - **DECLARES_METHOD** -> tutorial.control.functional.ISettingsCore.fini (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore - **DECLARES_METHOD** -> tutorial.control.functional.ISettingsCore.applyStorages (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore - **DECLARES_PROPERTY** -> tutorial.control.functional.ISettingsCore.interfaceScale (Runtime property descriptor)
- tutorial.control.functional.ISettingsCore - **DECLARES_METHOD** -> tutorial.control.functional.ISettingsCore.packSettings (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore - **DECLARES_METHOD** -> tutorial.control.functional.ISettingsCore.isSettingChanged (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore - **DECLARES_METHOD** -> tutorial.control.functional.ISettingsCore.clear (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore - **DECLARES_PROPERTY** -> tutorial.control.functional.ISettingsCore.serverSettings (Runtime property descriptor)
- tutorial.control.functional.ISettingsCore - **DECLARES_METHOD** -> tutorial.control.functional.ISettingsCore.init (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore - **DECLARES_METHOD** -> tutorial.control.functional.ISettingsCore.previewSetting (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore - **DECLARES_METHOD** -> tutorial.control.functional.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore - **DECLARES_METHOD** -> tutorial.control.functional.ISettingsCore.getSetting (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore - **DECLARES_METHOD** -> tutorial.control.functional.ISettingsCore.getApplyMethod (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore - **DECLARES_PROPERTY** -> tutorial.control.functional.ISettingsCore.storages (Runtime property descriptor)
- tutorial.control.functional.ISettingsCore - **DECLARES_PROPERTY** -> tutorial.control.functional.ISettingsCore.options (Runtime property descriptor)
- tutorial.control.functional.ISettingsCore - **DECLARES_METHOD** -> tutorial.control.functional.ISettingsCore.applySettings (Runtime class dictionary)
- tutorial.control.functional.ISettingsCore - **DECLARES_METHOD** -> tutorial.control.functional.ISettingsCore.confirmChanges (Runtime class dictionary)
- tutorial.control.functional.FunctionalComponentOnSceneCondition - **INHERITS** -> tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalComponentOnSceneCondition - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalComponentOnSceneCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional - **IMPORTS** -> tutorial.data.chapter (Runtime module namespace reference)
- tutorial.control.functional.FunctionalViewPresentCondition - **INHERITS** -> tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalViewPresentCondition - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalViewPresentCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional - **IMPORTS** -> tutorial.control.game_vars (Runtime module namespace reference)
- tutorial.control.functional.FunctionalGlobalDeactivateEffect - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalGlobalDeactivateEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalGlobalDeactivateEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalConnectedItemCondition - **INHERITS** -> tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalConnectedItemCondition - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalConnectedItemCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext - **INHERITS** -> tutorial.control.TutorialProxyHolder (Runtime class __bases__)
- tutorial.control.functional.FunctionalChapterContext - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalChapterContext.invalidate (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalChapterContext.getAction (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalChapterContext.updatePostScene (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalChapterContext.isAllowedToFight (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalChapterContext.updatePreScene (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalChapterContext.clear (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalChapterContext.removeAction (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalChapterContext.setAllowedToFight (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalChapterContext.setAction (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalChapterContext.onItemLost (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalChapterContext._updateGlobalRuntimeEffects (Runtime class dictionary)
- tutorial.control.functional.FunctionalChapterContext - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalChapterContext.onStartLongEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalComplexConditionAnd - **INHERITS** -> tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalComplexConditionAnd - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalComplexConditionAnd.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalShowDialogEffect - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalShowDialogEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalShowDialogEffect.isInstantaneous (Runtime class dictionary)
- tutorial.control.functional.FunctionalShowDialogEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalShowDialogEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalShowDialogEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalShowDialogEffect.isStillRunning (Runtime class dictionary)
- tutorial.control.functional - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- tutorial.control.functional.FunctionalComplexConditionOr - **INHERITS** -> tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalComplexConditionOr - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalComplexConditionOr.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalCurrentSceneCondition - **INHERITS** -> tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalCurrentSceneCondition - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalCurrentSceneCondition.isConditionOk (Runtime class dictionary)
- tutorial.control.functional.FunctionalDeactivateEffect - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalDeactivateEffect - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalDeactivateEffect.triggerEffect (Runtime class dictionary)
- tutorial.control.functional.FunctionalRemoveAction - **INHERITS** -> tutorial.control.functional.FunctionalEffect (Runtime class __bases__)
- tutorial.control.functional.FunctionalRemoveAction - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalRemoveAction.triggerEffect (Runtime class dictionary)
- tutorial.control.functional - **IMPORTS** -> Event (Runtime module namespace reference)
- tutorial.control.functional.FunctionalVarDefinedCondition - **INHERITS** -> tutorial.control.functional.FunctionalCondition (Runtime class __bases__)
- tutorial.control.functional.FunctionalVarDefinedCondition - **DECLARES_METHOD** -> tutorial.control.functional.FunctionalVarDefinedCondition.isConditionOk (Runtime class dictionary)