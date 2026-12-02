# gui.ClientUpdateManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.ClientUpdateManager
- **Objects:** 21
- **Updated:** 2026-12-02 11:00:40

## Objects

### gui.ClientUpdateManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/ClientUpdateManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Currency", 
    "_ClientUpdateManager", 
    "absolute_import", 
    "functools", 
    "g_clientUpdateManager", 
    "inspect", 
    "safeExecute", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.ClientUpdateManager.Currency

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.ClientUpdateManager.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientUpdateManager.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.ClientUpdateManager.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientUpdateManager.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.ClientUpdateManager.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientUpdateManager.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.ClientUpdateManager._ClientUpdateManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "EVENT_TYPE_DELIMITER", 
    "_ClientUpdateManager__clearRemoved", 
    "_ClientUpdateManager__processPath", 
    "_ClientUpdateManager__subscribeHandler", 
    "_ClientUpdateManager__unsubscribeHandler", 
    "addCallback", 
    "addCallbacks", 
    "addCurrencyCallback", 
    "addMoneyCallback", 
    "removeCallback", 
    "removeCurrencyCallback", 
    "removeObjectCallbacks", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__clearRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__processPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diffpath, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Platform and System Integration

### gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__subscribeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler, diffpath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__unsubscribeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler, diffpath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.ClientUpdateManager._ClientUpdateManager.addCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diffpath, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.ClientUpdateManager._ClientUpdateManager.addCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, map_of_handlers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.ClientUpdateManager._ClientUpdateManager.addCurrencyCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.ClientUpdateManager._ClientUpdateManager.addMoneyCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.ClientUpdateManager._ClientUpdateManager.removeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diffpath, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.ClientUpdateManager._ClientUpdateManager.removeCurrencyCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.ClientUpdateManager._ClientUpdateManager.removeObjectCallbacks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.ClientUpdateManager._ClientUpdateManager.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.ClientUpdateManager.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.ClientUpdateManager.safeExecute

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (function)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.ClientUpdateManager.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.ClientUpdateManager - **IMPORTS** -> inspect (Runtime module namespace reference)
- gui.ClientUpdateManager.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ClientUpdateManager.Currency - **DECLARES_METHOD** -> gui.ClientUpdateManager.Currency.currencyExternalName (Runtime class dictionary)
- gui.ClientUpdateManager.Currency - **DECLARES_METHOD** -> gui.ClientUpdateManager.Currency.currencyInternalName (Runtime class dictionary)
- gui.ClientUpdateManager.Currency - **DECLARES_METHOD** -> gui.ClientUpdateManager.Currency.convertExternal (Runtime class dictionary)
- gui.ClientUpdateManager - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.ClientUpdateManager._ClientUpdateManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ClientUpdateManager._ClientUpdateManager - **DECLARES_METHOD** -> gui.ClientUpdateManager._ClientUpdateManager.addCallbacks (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager - **DECLARES_METHOD** -> gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__unsubscribeHandler (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager - **DECLARES_METHOD** -> gui.ClientUpdateManager._ClientUpdateManager.addMoneyCallback (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager - **DECLARES_METHOD** -> gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__subscribeHandler (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager - **DECLARES_METHOD** -> gui.ClientUpdateManager._ClientUpdateManager.update (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager - **DECLARES_METHOD** -> gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__processPath (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager - **DECLARES_METHOD** -> gui.ClientUpdateManager._ClientUpdateManager.removeCurrencyCallback (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager - **DECLARES_METHOD** -> gui.ClientUpdateManager._ClientUpdateManager.removeObjectCallbacks (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager - **DECLARES_METHOD** -> gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__clearRemoved (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager - **DECLARES_METHOD** -> gui.ClientUpdateManager._ClientUpdateManager.removeCallback (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager - **DECLARES_METHOD** -> gui.ClientUpdateManager._ClientUpdateManager.addCurrencyCallback (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager - **DECLARES_METHOD** -> gui.ClientUpdateManager._ClientUpdateManager.addCallback (Runtime class dictionary)
- gui.ClientUpdateManager - **IMPORTS** -> functools (Runtime module namespace reference)