# visual_script.multi_plan_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.multi_plan_provider
- **Objects:** 51
- **Updated:** 2026-12-02 11:23:33

## Objects

### visual_script.multi_plan_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/multi_plan_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "Any", 
    "CallableProviderType", 
    "IS_DEVELOPMENT", 
    "Iterable", 
    "MultiPlanCache", 
    "MultiPlanProvider", 
    "PlanHolder", 
    "PlanTags", 
    "SoftException", 
    "VSE", 
    "VScriptContext", 
    "absolute_import", 
    "lmap", 
    "makeMultiPlanProvider", 
    "viewvalues"
  ]
}

### visual_script.multi_plan_provider.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.multi_plan_provider.CallableProviderType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ARENA", 
    "DEATH_ZONES", 
    "ENTITY", 
    "HANGAR", 
    "LOOT"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### visual_script.multi_plan_provider.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### visual_script.multi_plan_provider.Iterable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Iterable", 
    "typing.Generic"
  ]
}

### visual_script.multi_plan_provider.Iterable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.Iterable"
}

### visual_script.multi_plan_provider.MultiPlanCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "destroy", 
    "getPlan"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.multi_plan_provider.MultiPlanCache.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanCache"
}

**Additional Topics:** Damage and Destruction

### visual_script.multi_plan_provider.MultiPlanCache.getPlan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentName, planNamesAndParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanCache"
}

### visual_script.multi_plan_provider.MultiPlanProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "LOAD_OVER_TIME", 
    "PLAN_KEY_SEPARATOR", 
    "_MultiPlanProvider__convertParams", 
    "_loadPlan", 
    "destroy", 
    "get", 
    "getPlanNameWithKey", 
    "isError", 
    "isLoaded", 
    "load", 
    "pause", 
    "removePlan", 
    "reset", 
    "restart", 
    "setContext", 
    "setOptionalInputParam", 
    "setOptionalInputParams", 
    "start", 
    "startPlan", 
    "stop", 
    "stopPlan"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.multi_plan_provider.MultiPlanProvider._MultiPlanProvider__convertParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inputParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider._loadPlan

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

**Additional Topics:** Damage and Destruction

### visual_script.multi_plan_provider.MultiPlanProvider.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.getPlanNameWithKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.isError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.isLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.pause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.removePlan

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.restart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.setContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, context)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

**Additional Topics:** Localization and Text

### visual_script.multi_plan_provider.MultiPlanProvider.setOptionalInputParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

**Additional Topics:** Controls and Input

### visual_script.multi_plan_provider.MultiPlanProvider.setOptionalInputParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

**Additional Topics:** Controls and Input

### visual_script.multi_plan_provider.MultiPlanProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.startPlan

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.stopPlan

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.PlanHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ERROR", 
    "INACTIVE", 
    "LOADED", 
    "LOADING", 
    "LOAD_CANCELED", 
    "_PlanHolder__inputParamCache", 
    "_PlanHolder__planName", 
    "_fetchInputParams", 
    "autoStart", 
    "isError", 
    "isLoadCanceled", 
    "isLoaded", 
    "key", 
    "load", 
    "loadOverTime", 
    "loadState", 
    "onLoad", 
    "params", 
    "plan", 
    "setOptionalInputParam", 
    "setOptionalInputParams", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.multi_plan_provider.PlanHolder._fetchInputParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

**Additional Topics:** Controls and Input

### visual_script.multi_plan_provider.PlanHolder.isError

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

### visual_script.multi_plan_provider.PlanHolder.isLoadCanceled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

### visual_script.multi_plan_provider.PlanHolder.isLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

### visual_script.multi_plan_provider.PlanHolder.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, planName, aspect, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

### visual_script.multi_plan_provider.PlanHolder.loadOverTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, planName, aspect, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

### visual_script.multi_plan_provider.PlanHolder.onLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

### visual_script.multi_plan_provider.PlanHolder.setOptionalInputParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

**Additional Topics:** Controls and Input

### visual_script.multi_plan_provider.PlanHolder.setOptionalInputParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

**Additional Topics:** Controls and Input

### visual_script.multi_plan_provider.PlanHolder.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

### visual_script.multi_plan_provider.PlanTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EXTRA_TAGS", 
    "_tags", 
    "tags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.multi_plan_provider.PlanTags.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.multi_plan_provider.PlanTags"
}

### visual_script.multi_plan_provider.SoftException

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

**Additional Topics:** Logging and Diagnostics

### visual_script.multi_plan_provider.VScriptContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_is_sub_class_of", 
    "_vse_aspect", 
    "destroy", 
    "triggerEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### visual_script.multi_plan_provider.VScriptContext._is_sub_class_of

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cls_name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.VScriptContext"
}

**Additional Topics:** Localization and Text

### visual_script.multi_plan_provider.VScriptContext._vse_aspect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.multi_plan_provider.VScriptContext"
}

**Additional Topics:** Localization and Text

### visual_script.multi_plan_provider.VScriptContext.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.VScriptContext"
}

**Additional Topics:** Damage and Destruction, Localization and Text

### visual_script.multi_plan_provider.VScriptContext.triggerEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.multi_plan_provider.VScriptContext"
}

**Additional Topics:** Events and Handlers, Localization and Text

### visual_script.multi_plan_provider.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Maps and Environment

### visual_script.multi_plan_provider.makeMultiPlanProvider

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.multi_plan_provider.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- visual_script.multi_plan_provider.PlanTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.multi_plan_provider.PlanTags - **DECLARES_PROPERTY** -> visual_script.multi_plan_provider.PlanTags.tags (Runtime property descriptor)
- visual_script.multi_plan_provider.MultiPlanCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.multi_plan_provider.MultiPlanCache - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanCache.getPlan (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanCache - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanCache.destroy (Runtime class dictionary)
- visual_script.multi_plan_provider.VScriptContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.multi_plan_provider.VScriptContext - **DECLARES_METHOD** -> visual_script.multi_plan_provider.VScriptContext.triggerEvent (Runtime class dictionary)
- visual_script.multi_plan_provider.VScriptContext - **DECLARES_PROPERTY** -> visual_script.multi_plan_provider.VScriptContext._vse_aspect (Runtime property descriptor)
- visual_script.multi_plan_provider.VScriptContext - **DECLARES_METHOD** -> visual_script.multi_plan_provider.VScriptContext.destroy (Runtime class dictionary)
- visual_script.multi_plan_provider.VScriptContext - **DECLARES_METHOD** -> visual_script.multi_plan_provider.VScriptContext._is_sub_class_of (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider.load (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider.setOptionalInputParams (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider.get (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider.stop (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider.startPlan (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider.isLoaded (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider.stopPlan (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider._loadPlan (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider._MultiPlanProvider__convertParams (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider.setContext (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider.isError (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider.reset (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider.pause (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider.getPlanNameWithKey (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider.restart (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider.start (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider.removePlan (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider.setOptionalInputParam (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider - **DECLARES_METHOD** -> visual_script.multi_plan_provider.MultiPlanProvider.destroy (Runtime class dictionary)
- visual_script.multi_plan_provider - **IMPORTS** -> VSE (Runtime module namespace reference)
- visual_script.multi_plan_provider.PlanHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.multi_plan_provider.PlanHolder - **DECLARES_METHOD** -> visual_script.multi_plan_provider.PlanHolder.load (Runtime class dictionary)
- visual_script.multi_plan_provider.PlanHolder - **DECLARES_METHOD** -> visual_script.multi_plan_provider.PlanHolder.loadOverTime (Runtime class dictionary)
- visual_script.multi_plan_provider.PlanHolder - **DECLARES_METHOD** -> visual_script.multi_plan_provider.PlanHolder.setOptionalInputParams (Runtime class dictionary)
- visual_script.multi_plan_provider.PlanHolder - **DECLARES_METHOD** -> visual_script.multi_plan_provider.PlanHolder.onLoad (Runtime class dictionary)
- visual_script.multi_plan_provider.PlanHolder - **DECLARES_PROPERTY** -> visual_script.multi_plan_provider.PlanHolder.isLoaded (Runtime property descriptor)
- visual_script.multi_plan_provider.PlanHolder - **DECLARES_PROPERTY** -> visual_script.multi_plan_provider.PlanHolder.isError (Runtime property descriptor)
- visual_script.multi_plan_provider.PlanHolder - **DECLARES_METHOD** -> visual_script.multi_plan_provider.PlanHolder.setOptionalInputParam (Runtime class dictionary)
- visual_script.multi_plan_provider.PlanHolder - **DECLARES_METHOD** -> visual_script.multi_plan_provider.PlanHolder.start (Runtime class dictionary)
- visual_script.multi_plan_provider.PlanHolder - **DECLARES_PROPERTY** -> visual_script.multi_plan_provider.PlanHolder.isLoadCanceled (Runtime property descriptor)
- visual_script.multi_plan_provider.PlanHolder - **DECLARES_METHOD** -> visual_script.multi_plan_provider.PlanHolder._fetchInputParams (Runtime class dictionary)
- visual_script.multi_plan_provider.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- visual_script.multi_plan_provider.Iterable - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- visual_script.multi_plan_provider.Iterable - **INHERITS** -> typing.Generic (Runtime class __bases__)
- visual_script.multi_plan_provider.Iterable - **DECLARES_METHOD** -> visual_script.multi_plan_provider.Iterable._gorg (Runtime class dictionary)