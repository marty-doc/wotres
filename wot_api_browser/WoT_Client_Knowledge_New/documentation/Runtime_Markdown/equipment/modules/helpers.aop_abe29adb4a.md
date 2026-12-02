# helpers.aop

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.aop
- **Objects:** 49
- **Updated:** 2026-12-02 11:18:12

## Objects

### helpers.aop

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/aop.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "Aspect", 
    "AspectType", 
    "CallData", 
    "DummyAspect", 
    "Pointcut", 
    "PointcutType", 
    "Weaver", 
    "_addPointcutableTag", 
    "_hasWrappedMethod", 
    "_isearch", 
    "_logger", 
    "_pointcutableCriteria", 
    "_regexpCriteria", 
    "_restore", 
    "absolute_import", 
    "copy", 
    "execFunction", 
    "logging", 
    "partial", 
    "pointcutable", 
    "raise_", 
    "re", 
    "sys", 
    "traceback", 
    "types", 
    "weakref", 
    "wrap"
  ]
}

### helpers.aop.Aspect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "atCall", 
    "atRaise", 
    "atReturn", 
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.aop.Aspect.atCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.Aspect"
}

**Additional Topics:** Client-Server Communication

### helpers.aop.Aspect.atRaise

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.Aspect"
}

### helpers.aop.Aspect.atReturn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.Aspect"
}

### helpers.aop.Aspect.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.Aspect"
}

### helpers.aop.AspectType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

type(object) -> the object's type
type(name, bases, dict) -> a new type

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.aop.AspectType.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.AspectType"
}

### helpers.aop.CallData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_packArgs", 
    "args", 
    "avoid", 
    "change", 
    "changeArgs", 
    "cls", 
    "exception", 
    "exceptionIs", 
    "findArg", 
    "function", 
    "kwargs", 
    "returned", 
    "self"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication

### helpers.aop.CallData._packArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.CallData"
}

**Additional Topics:** Client-Server Communication

### helpers.aop.CallData.args

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.aop.CallData"
}

**Additional Topics:** Client-Server Communication

### helpers.aop.CallData.avoid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.CallData"
}

**Additional Topics:** Client-Server Communication

### helpers.aop.CallData.change

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.CallData"
}

**Additional Topics:** Client-Server Communication

### helpers.aop.CallData.changeArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *changes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.CallData"
}

**Additional Topics:** Client-Server Communication

### helpers.aop.CallData.cls

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.aop.CallData"
}

**Additional Topics:** Client-Server Communication

### helpers.aop.CallData.exception

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.aop.CallData"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics

### helpers.aop.CallData.exceptionIs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.CallData"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics

### helpers.aop.CallData.findArg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argIndex, argName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.CallData"
}

**Additional Topics:** Client-Server Communication

### helpers.aop.CallData.function

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.aop.CallData"
}

**Additional Topics:** Client-Server Communication

### helpers.aop.CallData.kwargs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.aop.CallData"
}

**Additional Topics:** Client-Server Communication

### helpers.aop.CallData.returned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.aop.CallData"
}

**Additional Topics:** Client-Server Communication

### helpers.aop.CallData.self

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.aop.CallData"
}

**Additional Topics:** Client-Server Communication

### helpers.aop.DummyAspect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "atCall"
  ], 
  "bases": [
    "helpers.aop.Aspect"
  ]
}

### helpers.aop.DummyAspect.atCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.DummyAspect"
}

**Additional Topics:** Client-Server Communication

### helpers.aop.Pointcut

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addAspect", 
    "clear", 
    "getNs"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### helpers.aop.Pointcut.addAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aspect, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.Pointcut"
}

### helpers.aop.Pointcut.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.Pointcut"
}

### helpers.aop.Pointcut.getNs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.Pointcut"
}

### helpers.aop.PointcutType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

type(object) -> the object's type
type(name, bases, dict) -> a new type

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.aop.PointcutType.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.PointcutType"
}

### helpers.aop.Weaver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Weaver__pointcuts", 
    "addAspect", 
    "avoid", 
    "clear", 
    "findPointcut", 
    "weave"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.aop.Weaver.addAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, aspect, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.Weaver"
}

### helpers.aop.Weaver.avoid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.Weaver"
}

### helpers.aop.Weaver.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.Weaver"
}

### helpers.aop.Weaver.findPointcut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointcut)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.Weaver"
}

### helpers.aop.Weaver.weave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.aop.Weaver"
}

### helpers.aop._addPointcutableTag

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.aop._hasWrappedMethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clazz, function)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.aop._isearch

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ns, criteria)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.aop._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### helpers.aop._pointcutableCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func, pointcutTag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.aop._regexpCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func, regexp, match)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.aop._restore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ns, wrapper)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### helpers.aop.copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (wrapper, wrapped)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.aop.execFunction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (wrapped, args, kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.aop.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.aop.pointcutable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pointcutTag=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.aop.raise_

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.aop.wrap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- helpers.aop - **IMPORTS** -> traceback (Runtime module namespace reference)
- helpers.aop.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.aop.PointcutType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.aop.PointcutType - **DECLARES_METHOD** -> helpers.aop.PointcutType.mro (Runtime class dictionary)
- helpers.aop - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- helpers.aop.Weaver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.aop.Weaver - **DECLARES_METHOD** -> helpers.aop.Weaver.clear (Runtime class dictionary)
- helpers.aop.Weaver - **DECLARES_METHOD** -> helpers.aop.Weaver.findPointcut (Runtime class dictionary)
- helpers.aop.Weaver - **DECLARES_METHOD** -> helpers.aop.Weaver.addAspect (Runtime class dictionary)
- helpers.aop.Weaver - **DECLARES_METHOD** -> helpers.aop.Weaver.avoid (Runtime class dictionary)
- helpers.aop.Weaver - **DECLARES_METHOD** -> helpers.aop.Weaver.weave (Runtime class dictionary)
- helpers.aop - **IMPORTS** -> types (Runtime module namespace reference)
- helpers.aop.DummyAspect - **INHERITS** -> helpers.aop.Aspect (Runtime class __bases__)
- helpers.aop.DummyAspect - **DECLARES_METHOD** -> helpers.aop.DummyAspect.atCall (Runtime class dictionary)
- helpers.aop.CallData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.aop.CallData - **DECLARES_PROPERTY** -> helpers.aop.CallData.function (Runtime property descriptor)
- helpers.aop.CallData - **DECLARES_METHOD** -> helpers.aop.CallData.exceptionIs (Runtime class dictionary)
- helpers.aop.CallData - **DECLARES_METHOD** -> helpers.aop.CallData.findArg (Runtime class dictionary)
- helpers.aop.CallData - **DECLARES_PROPERTY** -> helpers.aop.CallData.returned (Runtime property descriptor)
- helpers.aop.CallData - **DECLARES_PROPERTY** -> helpers.aop.CallData.self (Runtime property descriptor)
- helpers.aop.CallData - **DECLARES_PROPERTY** -> helpers.aop.CallData.args (Runtime property descriptor)
- helpers.aop.CallData - **DECLARES_PROPERTY** -> helpers.aop.CallData.exception (Runtime property descriptor)
- helpers.aop.CallData - **DECLARES_METHOD** -> helpers.aop.CallData._packArgs (Runtime class dictionary)
- helpers.aop.CallData - **DECLARES_METHOD** -> helpers.aop.CallData.changeArgs (Runtime class dictionary)
- helpers.aop.CallData - **DECLARES_PROPERTY** -> helpers.aop.CallData.kwargs (Runtime property descriptor)
- helpers.aop.CallData - **DECLARES_METHOD** -> helpers.aop.CallData.avoid (Runtime class dictionary)
- helpers.aop.CallData - **DECLARES_METHOD** -> helpers.aop.CallData.change (Runtime class dictionary)
- helpers.aop.CallData - **DECLARES_PROPERTY** -> helpers.aop.CallData.cls (Runtime property descriptor)
- helpers.aop - **IMPORTS** -> sys (Runtime module namespace reference)
- helpers.aop.AspectType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.aop.AspectType - **DECLARES_METHOD** -> helpers.aop.AspectType.mro (Runtime class dictionary)
- helpers.aop - **IMPORTS** -> logging (Runtime module namespace reference)
- helpers.aop - **IMPORTS** -> re (Runtime module namespace reference)
- helpers.aop.Pointcut - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- helpers.aop.Pointcut - **DECLARES_METHOD** -> helpers.aop.Pointcut.getNs (Runtime class dictionary)
- helpers.aop.Pointcut - **DECLARES_METHOD** -> helpers.aop.Pointcut.clear (Runtime class dictionary)
- helpers.aop.Pointcut - **DECLARES_METHOD** -> helpers.aop.Pointcut.addAspect (Runtime class dictionary)
- helpers.aop - **IMPORTS** -> weakref (Runtime module namespace reference)
- helpers.aop.Aspect - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.aop.Aspect - **DECLARES_METHOD** -> helpers.aop.Aspect.atCall (Runtime class dictionary)
- helpers.aop.Aspect - **DECLARES_METHOD** -> helpers.aop.Aspect.atRaise (Runtime class dictionary)
- helpers.aop.Aspect - **DECLARES_METHOD** -> helpers.aop.Aspect.clear (Runtime class dictionary)
- helpers.aop.Aspect - **DECLARES_METHOD** -> helpers.aop.Aspect.atReturn (Runtime class dictionary)