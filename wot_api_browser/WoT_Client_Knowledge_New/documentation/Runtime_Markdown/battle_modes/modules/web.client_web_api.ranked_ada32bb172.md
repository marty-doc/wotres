# web.client_web_api.ranked

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/web.client_web_api.ranked
- **Objects:** 21
- **Updated:** 2026-12-02 11:23:39

## Objects

### web.client_web_api.ranked

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/client_web_api/ranked/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BROWSER_BRIDGE_EVENT", 
    "BrowsersBridgeC2W", 
    "C2WHandler", 
    "RankedEventHandler", 
    "_ALLOWED_TOKENS", 
    "absolute_import", 
    "c2w", 
    "g_clientUpdateManager", 
    "g_eventBus"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.client_web_api.ranked.BROWSER_BRIDGE_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

browser_bridge_event

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.client_web_api.ranked.BrowsersBridgeC2W

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_BrowsersBridgeC2W__handleProxyData", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.client_web_api.ranked.BrowsersBridgeC2W._BrowsersBridgeC2W__handleProxyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.ranked.BrowsersBridgeC2W"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.client_web_api.ranked.BrowsersBridgeC2W.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.ranked.BrowsersBridgeC2W"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.client_web_api.ranked.BrowsersBridgeC2W.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.ranked.BrowsersBridgeC2W"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.client_web_api.ranked.C2WHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.client_web_api.ranked.C2WHandler._C2WHandler__cachePrevious

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.ranked.C2WHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.client_web_api.ranked.C2WHandler._C2WHandler__hashedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.ranked.C2WHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### web.client_web_api.ranked.C2WHandler._C2WHandler__isDuplicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.ranked.C2WHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.client_web_api.ranked.C2WHandler._sendWebEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.ranked.C2WHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### web.client_web_api.ranked.C2WHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.ranked.C2WHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.client_web_api.ranked.C2WHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.ranked.C2WHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.client_web_api.ranked.C2WHandler.preventIdentical

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.ranked.C2WHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### web.client_web_api.ranked.RankedEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_RankedEventHandler__onTokensUpdate", 
    "_RankedEventHandler__sendTokens", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### web.client_web_api.ranked.RankedEventHandler._RankedEventHandler__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.ranked.RankedEventHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### web.client_web_api.ranked.RankedEventHandler._RankedEventHandler__sendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.ranked.RankedEventHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### web.client_web_api.ranked.RankedEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.ranked.RankedEventHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### web.client_web_api.ranked.RankedEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.ranked.RankedEventHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### web.client_web_api.ranked.c2w

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.client_web_api.ranked.g_clientUpdateManager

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- web.client_web_api.ranked.BrowsersBridgeC2W - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.ranked.BrowsersBridgeC2W - **DECLARES_METHOD** -> web.client_web_api.ranked.BrowsersBridgeC2W.fini (Runtime class dictionary)
- web.client_web_api.ranked.BrowsersBridgeC2W - **DECLARES_METHOD** -> web.client_web_api.ranked.BrowsersBridgeC2W.init (Runtime class dictionary)
- web.client_web_api.ranked.BrowsersBridgeC2W - **DECLARES_METHOD** -> web.client_web_api.ranked.BrowsersBridgeC2W._BrowsersBridgeC2W__handleProxyData (Runtime class dictionary)
- web.client_web_api.ranked.RankedEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.ranked.RankedEventHandler - **DECLARES_METHOD** -> web.client_web_api.ranked.RankedEventHandler.fini (Runtime class dictionary)
- web.client_web_api.ranked.RankedEventHandler - **DECLARES_METHOD** -> web.client_web_api.ranked.RankedEventHandler.init (Runtime class dictionary)
- web.client_web_api.ranked.RankedEventHandler - **DECLARES_METHOD** -> web.client_web_api.ranked.RankedEventHandler._RankedEventHandler__onTokensUpdate (Runtime class dictionary)
- web.client_web_api.ranked.RankedEventHandler - **DECLARES_METHOD** -> web.client_web_api.ranked.RankedEventHandler._RankedEventHandler__sendTokens (Runtime class dictionary)
- web.client_web_api.ranked.C2WHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.client_web_api.ranked.C2WHandler - **DECLARES_PROPERTY** -> web.client_web_api.ranked.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.ranked.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.ranked.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.ranked.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.ranked.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.ranked.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.ranked.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.ranked.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.ranked.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.ranked.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.ranked.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.ranked.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.ranked.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.ranked - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)