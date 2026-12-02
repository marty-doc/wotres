# web.web_client_api

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api
- **Objects:** 60
- **Updated:** 2026-12-02 11:23:40

## Objects

### web.web_client_api

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "CommandHandler", 
    "Event", 
    "Field", 
    "FunctionType", 
    "ISchemeMeta", 
    "Schema", 
    "Schema2Command", 
    "SoftException", 
    "SubCommand", 
    "W2CSchema", 
    "W2CSchemaMeta", 
    "WebCommandException", 
    "WebCommandHandler", 
    "WebCommandSchema", 
    "_CallbackDispatcher", 
    "_OverriddenMeta", 
    "_TypeType", 
    "_W2CApi", 
    "_logger", 
    "_makeOverriddenSchema", 
    "absolute_import", 
    "arenas", 
    "basestring", 
    "battle_pass", 
    "battle_royale", 
    "blueprints_convert_sale", 
    "chain", 
    "clans", 
    "common", 
    "createCommandHandler", 
    "createSubCommandsHandler", 
    "exchange", 
    "frontline", 
    "getargspec", 
    "hero_tank", 
    "inspect", 
    "instantiateCommand", 
    "iteritems", 
    "itervalues", 
    "json", 
    "live_ops_web_events", 
    "logging", 
    "loot_boxes_system", 
    "partial", 
    "platform", 
    "promo", 
    "quests", 
    "ranked_battles", 
    "reactive_comm", 
    "referral_program", 
    "request", 
    "rewards", 
    "seniority_awards", 
    "shop", 
    "social", 
    "sound", 
    "strongholds", 
    "typing", 
    "ui", 
    "uilogging", 
    "uniprof", 
    "vehicles", 
    "w2c", 
    "w2capi", 
    "weakref", 
    "webApiCollection", 
    "with_metaclass"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.CommandHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.FunctionType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

function(code, globals[, name[, argdefs[, closure]]])

Create a function object from a code object and a dictionary.
The optional name string overrides the name from the code object.
The optional argdefs tuple specifies the default argument values.
The optional closure tuple supplies the bindings for free variables.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "func_closure", 
    "func_code", 
    "func_defaults", 
    "func_dict", 
    "func_doc", 
    "func_globals", 
    "func_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ISchemeMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setDefault", 
    "toObject", 
    "validate"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ISchemeMeta.setDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ISchemeMeta"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ISchemeMeta.toObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ISchemeMeta"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ISchemeMeta.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ISchemeMeta"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### web.web_client_api.Schema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "instantiate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.Schema.instantiate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.Schema"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.Schema2Command

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.Schema2Command.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.Schema2Command"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.SoftException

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.SubCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "handler", 
    "hasHandler", 
    "hasSubSchema", 
    "subSchema"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.SubCommand.hasHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.SubCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.SubCommand.hasSubSchema

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.SubCommand"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.W2CSchemaMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_W2CSchemaMeta__validateField", 
    "setDefault", 
    "toObject", 
    "validate"
  ], 
  "bases": [
    "web.web_client_api.ISchemeMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.W2CSchemaMeta._W2CSchemaMeta__validateField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (schema, key, data, required)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.W2CSchemaMeta"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### web.web_client_api.W2CSchemaMeta.setDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.W2CSchemaMeta"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.W2CSchemaMeta.toObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.W2CSchemaMeta"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.W2CSchemaMeta.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.W2CSchemaMeta"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### web.web_client_api.WebCommandException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.WebCommandHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_WebCommandHandler__createCtx", 
    "addHandler", 
    "addHandlers", 
    "fini", 
    "handleCommand", 
    "handleWebCommand", 
    "removeHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.WebCommandHandler._WebCommandHandler__createCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandName, webId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.WebCommandHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.WebCommandHandler.addHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.WebCommandHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.WebCommandHandler.addHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handlers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.WebCommandHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.WebCommandHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.WebCommandHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.WebCommandHandler.handleCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.WebCommandHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.WebCommandHandler.handleWebCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.WebCommandHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.WebCommandHandler.removeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.WebCommandHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.WebCommandSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "command", 
    "params", 
    "web_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api._CallbackDispatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "call", 
    "callback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api._CallbackDispatcher.call

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api._CallbackDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api._CallbackDispatcher.callback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api._CallbackDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api._OverriddenMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "web.web_client_api.W2CSchemaMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api._TypeType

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

**Additional Topics:** Equipment and Consumables

### web.web_client_api._TypeType.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api._TypeType"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api._W2CApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api._makeOverriddenSchema

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.chain"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.chain"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.createCommandHandler

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.createSubCommandsHandler

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.getargspec

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.instantiateCommand

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (schema, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.partial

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

**Additional Topics:** Equipment and Consumables

### web.web_client_api.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.webApiCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*apiProviders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

## Relationships

- web.web_client_api - **IMPORTS** -> web.web_client_api.shop (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> web.web_client_api.hero_tank (Runtime module namespace reference)
- web.web_client_api.WebCommandException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api._TypeType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api._TypeType - **DECLARES_METHOD** -> web.web_client_api._TypeType.mro (Runtime class dictionary)
- web.web_client_api.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.chain - **DECLARES_METHOD** -> web.web_client_api.chain.from_iterable (Runtime class dictionary)
- web.web_client_api.chain - **DECLARES_METHOD** -> web.web_client_api.chain.next (Runtime class dictionary)
- web.web_client_api - **IMPORTS** -> web.web_client_api.ranked_battles (Runtime module namespace reference)
- web.web_client_api.SubCommand - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.SubCommand - **DECLARES_METHOD** -> web.web_client_api.SubCommand.hasHandler (Runtime class dictionary)
- web.web_client_api.SubCommand - **DECLARES_METHOD** -> web.web_client_api.SubCommand.hasSubSchema (Runtime class dictionary)
- web.web_client_api - **IMPORTS** -> web.web_client_api.quests (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> web.web_client_api.promo (Runtime module namespace reference)
- web.web_client_api.WebCommandHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.WebCommandHandler - **DECLARES_METHOD** -> web.web_client_api.WebCommandHandler.handleCommand (Runtime class dictionary)
- web.web_client_api.WebCommandHandler - **DECLARES_METHOD** -> web.web_client_api.WebCommandHandler.handleWebCommand (Runtime class dictionary)
- web.web_client_api.WebCommandHandler - **DECLARES_METHOD** -> web.web_client_api.WebCommandHandler.addHandlers (Runtime class dictionary)
- web.web_client_api.WebCommandHandler - **DECLARES_METHOD** -> web.web_client_api.WebCommandHandler.addHandler (Runtime class dictionary)
- web.web_client_api.WebCommandHandler - **DECLARES_METHOD** -> web.web_client_api.WebCommandHandler.fini (Runtime class dictionary)
- web.web_client_api.WebCommandHandler - **DECLARES_METHOD** -> web.web_client_api.WebCommandHandler.removeHandler (Runtime class dictionary)
- web.web_client_api.WebCommandHandler - **DECLARES_METHOD** -> web.web_client_api.WebCommandHandler._WebCommandHandler__createCtx (Runtime class dictionary)
- web.web_client_api - **IMPORTS** -> web.web_client_api.arenas (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> web.web_client_api.frontline (Runtime module namespace reference)
- web.web_client_api.Schema - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.Schema - **DECLARES_METHOD** -> web.web_client_api.Schema.instantiate (Runtime class dictionary)
- web.web_client_api.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api - **IMPORTS** -> web.web_client_api.strongholds (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> web.web_client_api.platform (Runtime module namespace reference)
- web.web_client_api.WebCommandSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ISchemeMeta - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- web.web_client_api.ISchemeMeta - **DECLARES_METHOD** -> web.web_client_api.ISchemeMeta.setDefault (Runtime class dictionary)
- web.web_client_api.ISchemeMeta - **DECLARES_METHOD** -> web.web_client_api.ISchemeMeta.toObject (Runtime class dictionary)
- web.web_client_api.ISchemeMeta - **DECLARES_METHOD** -> web.web_client_api.ISchemeMeta.validate (Runtime class dictionary)
- web.web_client_api - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- web.web_client_api - **IMPORTS** -> json (Runtime module namespace reference)
- web.web_client_api.Schema2Command - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.Schema2Command - **DECLARES_METHOD** -> web.web_client_api.Schema2Command.clear (Runtime class dictionary)
- web.web_client_api - **IMPORTS** -> typing (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> web.web_client_api.uilogging (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> web.web_client_api.ui (Runtime module namespace reference)
- web.web_client_api._W2CApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api - **IMPORTS** -> web.web_client_api.seniority_awards (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> inspect (Runtime module namespace reference)
- web.web_client_api.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api - **IMPORTS** -> web.web_client_api.exchange (Runtime module namespace reference)
- web.web_client_api.CommandHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api - **IMPORTS** -> web.web_client_api.battle_pass (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> web.web_client_api.vehicles (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> web.web_client_api.live_ops_web_events (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> logging (Runtime module namespace reference)
- web.web_client_api._CallbackDispatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api._CallbackDispatcher - **DECLARES_METHOD** -> web.web_client_api._CallbackDispatcher.callback (Runtime class dictionary)
- web.web_client_api._CallbackDispatcher - **DECLARES_METHOD** -> web.web_client_api._CallbackDispatcher.call (Runtime class dictionary)
- web.web_client_api - **IMPORTS** -> web.web_client_api.clans (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> web.web_client_api.loot_boxes_system (Runtime module namespace reference)
- web.web_client_api.W2CSchemaMeta - **INHERITS** -> web.web_client_api.ISchemeMeta (Runtime class __bases__)
- web.web_client_api.W2CSchemaMeta - **DECLARES_METHOD** -> web.web_client_api.W2CSchemaMeta.validate (Runtime class dictionary)
- web.web_client_api.W2CSchemaMeta - **DECLARES_METHOD** -> web.web_client_api.W2CSchemaMeta.toObject (Runtime class dictionary)
- web.web_client_api.W2CSchemaMeta - **DECLARES_METHOD** -> web.web_client_api.W2CSchemaMeta._W2CSchemaMeta__validateField (Runtime class dictionary)
- web.web_client_api.W2CSchemaMeta - **DECLARES_METHOD** -> web.web_client_api.W2CSchemaMeta.setDefault (Runtime class dictionary)
- web.web_client_api.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- web.web_client_api - **IMPORTS** -> web.web_client_api.sound (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> web.web_client_api.battle_royale (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- web.web_client_api.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.Field - **DECLARES_METHOD** -> web.web_client_api.Field.hasType (Runtime class dictionary)
- web.web_client_api.Field - **DECLARES_METHOD** -> web.web_client_api.Field.hasValidator (Runtime class dictionary)
- web.web_client_api._OverriddenMeta - **INHERITS** -> web.web_client_api.W2CSchemaMeta (Runtime class __bases__)
- web.web_client_api - **IMPORTS** -> web.web_client_api.request (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> web.web_client_api.blueprints_convert_sale (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> weakref (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> web.web_client_api.reactive_comm (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> web.web_client_api.referral_program (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> web.web_client_api.common (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> web.web_client_api.social (Runtime module namespace reference)
- web.web_client_api - **IMPORTS** -> web.web_client_api.rewards (Runtime module namespace reference)
- web.web_client_api.FunctionType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- web.web_client_api.Event - **DECLARES_METHOD** -> web.web_client_api.Event.clear (Runtime class dictionary)