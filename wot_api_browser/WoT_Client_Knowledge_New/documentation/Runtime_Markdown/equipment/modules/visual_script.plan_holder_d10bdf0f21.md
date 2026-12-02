# visual_script.plan_holder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.plan_holder
- **Objects:** 14
- **Updated:** 2026-12-02 11:23:34

## Objects

### visual_script.plan_holder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/plan_holder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "LOG_ERROR", 
    "PlanHolder", 
    "absolute_import", 
    "viewitems"
  ]
}

### visual_script.plan_holder.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.plan_holder.PlanHolder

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

### visual_script.plan_holder.PlanHolder._fetchInputParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

**Additional Topics:** Controls and Input

### visual_script.plan_holder.PlanHolder.isError

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

### visual_script.plan_holder.PlanHolder.isLoadCanceled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

### visual_script.plan_holder.PlanHolder.isLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

### visual_script.plan_holder.PlanHolder.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, planName, aspect, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

### visual_script.plan_holder.PlanHolder.loadOverTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, planName, aspect, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

### visual_script.plan_holder.PlanHolder.onLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

### visual_script.plan_holder.PlanHolder.setOptionalInputParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

**Additional Topics:** Controls and Input

### visual_script.plan_holder.PlanHolder.setOptionalInputParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

**Additional Topics:** Controls and Input

### visual_script.plan_holder.PlanHolder.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

### visual_script.plan_holder.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- visual_script.plan_holder.PlanHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.plan_holder.PlanHolder - **DECLARES_METHOD** -> visual_script.plan_holder.PlanHolder.load (Runtime class dictionary)
- visual_script.plan_holder.PlanHolder - **DECLARES_METHOD** -> visual_script.plan_holder.PlanHolder.loadOverTime (Runtime class dictionary)
- visual_script.plan_holder.PlanHolder - **DECLARES_METHOD** -> visual_script.plan_holder.PlanHolder.setOptionalInputParams (Runtime class dictionary)
- visual_script.plan_holder.PlanHolder - **DECLARES_METHOD** -> visual_script.plan_holder.PlanHolder.onLoad (Runtime class dictionary)
- visual_script.plan_holder.PlanHolder - **DECLARES_PROPERTY** -> visual_script.plan_holder.PlanHolder.isLoaded (Runtime property descriptor)
- visual_script.plan_holder.PlanHolder - **DECLARES_PROPERTY** -> visual_script.plan_holder.PlanHolder.isError (Runtime property descriptor)
- visual_script.plan_holder.PlanHolder - **DECLARES_METHOD** -> visual_script.plan_holder.PlanHolder.setOptionalInputParam (Runtime class dictionary)
- visual_script.plan_holder.PlanHolder - **DECLARES_METHOD** -> visual_script.plan_holder.PlanHolder.start (Runtime class dictionary)
- visual_script.plan_holder.PlanHolder - **DECLARES_PROPERTY** -> visual_script.plan_holder.PlanHolder.isLoadCanceled (Runtime property descriptor)
- visual_script.plan_holder.PlanHolder - **DECLARES_METHOD** -> visual_script.plan_holder.PlanHolder._fetchInputParams (Runtime class dictionary)