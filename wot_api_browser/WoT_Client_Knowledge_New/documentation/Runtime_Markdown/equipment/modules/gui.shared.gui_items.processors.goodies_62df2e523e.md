# gui.shared.gui_items.processors.goodies

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.processors.goodies
- **Objects:** 51
- **Updated:** 2026-12-02 11:16:50

## Objects

### gui.shared.gui_items.processors.goodies

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/processors/goodies.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountCommands", 
    "BigWorld", 
    "BoosterActivator", 
    "BoosterBuyer", 
    "BoosterProcessor", 
    "BoosterSeller", 
    "BoosterTradeProcessor", 
    "CURRENCY_TO_SM_TYPE", 
    "Currency", 
    "ItemPrice", 
    "Processor", 
    "SM_TYPE", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "code2str", 
    "formatPrice", 
    "logging", 
    "makeI18nError", 
    "makeI18nSuccess", 
    "proc_plugs", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.BoosterActivator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getMsgCtx", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.goodies.BoosterProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.BoosterActivator._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterActivator"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.BoosterActivator._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterActivator"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.goodies.BoosterActivator._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterActivator"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.BoosterBuyer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getOpPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.goodies.BoosterTradeProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.BoosterBuyer._getOpPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterBuyer"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.BoosterBuyer._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterBuyer"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.goodies.BoosterBuyer._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterBuyer"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.BoosterProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_errorHandler", 
    "_formMessage", 
    "_getMsgCtx", 
    "_response"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.BoosterProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.BoosterProcessor._formMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.BoosterProcessor._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.BoosterProcessor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.BoosterSeller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getOpPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.goodies.BoosterTradeProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.BoosterSeller._getOpPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterSeller"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.BoosterSeller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterSeller"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.goodies.BoosterSeller._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterSeller"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.BoosterTradeProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getMsgCtx", 
    "_getOpPrice"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.goodies.BoosterProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.BoosterTradeProcessor._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterTradeProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.BoosterTradeProcessor._getOpPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterTradeProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### gui.shared.gui_items.processors.goodies.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.goodies.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.Currency"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### gui.shared.gui_items.processors.goodies.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.Currency"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### gui.shared.gui_items.processors.goodies.ItemPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.ItemPrice.defPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.ItemPrice.getActionPrc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.ItemPrice.getActionPrcAsMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.ItemPrice.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### gui.shared.gui_items.processors.goodies.ItemPrice.isActionPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.ItemPrice.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.ItemPrice.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.Processor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation, Store and Purchases

### gui.shared.gui_items.processors.goodies.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.goodies.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.goodies._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.code2str

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.formatPrice

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.makeI18nError

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.goodies.makeI18nSuccess

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

## Relationships

- gui.shared.gui_items.processors.goodies.BoosterSeller - **INHERITS** -> gui.shared.gui_items.processors.goodies.BoosterTradeProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.goodies.BoosterSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.BoosterSeller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.BoosterSeller._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.BoosterSeller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.goodies.BoosterProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.goodies.BoosterProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.BoosterProcessor._formMessage (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.BoosterProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.BoosterProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.BoosterProcessor._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- gui.shared.gui_items.processors.goodies - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.goodies.BoosterActivator - **INHERITS** -> gui.shared.gui_items.processors.goodies.BoosterProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.goodies.BoosterActivator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.BoosterActivator._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterActivator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.BoosterActivator._request (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterActivator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.BoosterActivator._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.goodies.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.processors.goodies.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.goodies.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.goodies.ItemPrice.price (Runtime property descriptor)
- gui.shared.gui_items.processors.goodies.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.ItemPrice.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.ItemPrice.isDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.goodies.ItemPrice.defPrice (Runtime property descriptor)
- gui.shared.gui_items.processors.goodies.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies - **IMPORTS** -> gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors.goodies.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.goodies.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.processors.goodies.BoosterBuyer - **INHERITS** -> gui.shared.gui_items.processors.goodies.BoosterTradeProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.goodies.BoosterBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.BoosterBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.BoosterBuyer._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.BoosterBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterTradeProcessor - **INHERITS** -> gui.shared.gui_items.processors.goodies.BoosterProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.goodies.BoosterTradeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.BoosterTradeProcessor._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterTradeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.goodies.BoosterTradeProcessor._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies - **IMPORTS** -> BigWorld (Runtime module namespace reference)