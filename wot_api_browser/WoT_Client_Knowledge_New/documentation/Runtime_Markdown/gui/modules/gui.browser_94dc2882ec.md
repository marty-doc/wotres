# gui.browser

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.browser
- **Objects:** 20
- **Updated:** 2026-12-02 11:04:43

## Objects

### gui.browser

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/browser.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BrowserViewWebHandlers", 
    "WebCommandHandler", 
    "WebEventSender", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.browser.BrowserViewWebHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BrowserViewWebHandlers__browser", 
    "_BrowserViewWebHandlers__onWebCommandCallback", 
    "_BrowserViewWebHandlers__onWebEventCallback", 
    "_BrowserViewWebHandlers__webCommandHandler", 
    "_BrowserViewWebHandlers__webEventSender", 
    "fini", 
    "handleCommand"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.browser.BrowserViewWebHandlers._BrowserViewWebHandlers__onWebCommandCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callbackData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.browser.BrowserViewWebHandlers"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### gui.browser.BrowserViewWebHandlers._BrowserViewWebHandlers__onWebEventCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callbackData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.browser.BrowserViewWebHandlers"
}

**Additional Topics:** Events and Handlers

### gui.browser.BrowserViewWebHandlers.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.browser.BrowserViewWebHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.browser.BrowserViewWebHandlers.handleCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.browser.BrowserViewWebHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.browser.WebCommandHandler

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

### gui.browser.WebCommandHandler._WebCommandHandler__createCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandName, webId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.browser.WebCommandHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.browser.WebCommandHandler.addHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.browser.WebCommandHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.browser.WebCommandHandler.addHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handlers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.browser.WebCommandHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.browser.WebCommandHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.browser.WebCommandHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.browser.WebCommandHandler.handleCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.browser.WebCommandHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.browser.WebCommandHandler.handleWebCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.browser.WebCommandHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.browser.WebCommandHandler.removeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.browser.WebCommandHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.browser.WebEventSender

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_createHandlers", 
    "fini", 
    "init", 
    "sendEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.browser.WebEventSender._createHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.browser.WebEventSender"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.browser.WebEventSender.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.browser.WebEventSender"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.browser.WebEventSender.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.browser.WebEventSender"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.browser.WebEventSender.sendEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.browser.WebEventSender"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.browser._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

## Relationships

- gui.browser.WebEventSender - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.browser.WebEventSender - **DECLARES_METHOD** -> gui.browser.WebEventSender.fini (Runtime class dictionary)
- gui.browser.WebEventSender - **DECLARES_METHOD** -> gui.browser.WebEventSender.sendEvent (Runtime class dictionary)
- gui.browser.WebEventSender - **DECLARES_METHOD** -> gui.browser.WebEventSender.init (Runtime class dictionary)
- gui.browser.WebEventSender - **DECLARES_METHOD** -> gui.browser.WebEventSender._createHandlers (Runtime class dictionary)
- gui.browser - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.browser - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.browser - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.browser.WebCommandHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.browser.WebCommandHandler - **DECLARES_METHOD** -> gui.browser.WebCommandHandler.handleCommand (Runtime class dictionary)
- gui.browser.WebCommandHandler - **DECLARES_METHOD** -> gui.browser.WebCommandHandler.handleWebCommand (Runtime class dictionary)
- gui.browser.WebCommandHandler - **DECLARES_METHOD** -> gui.browser.WebCommandHandler.addHandlers (Runtime class dictionary)
- gui.browser.WebCommandHandler - **DECLARES_METHOD** -> gui.browser.WebCommandHandler.addHandler (Runtime class dictionary)
- gui.browser.WebCommandHandler - **DECLARES_METHOD** -> gui.browser.WebCommandHandler.fini (Runtime class dictionary)
- gui.browser.WebCommandHandler - **DECLARES_METHOD** -> gui.browser.WebCommandHandler.removeHandler (Runtime class dictionary)
- gui.browser.WebCommandHandler - **DECLARES_METHOD** -> gui.browser.WebCommandHandler._WebCommandHandler__createCtx (Runtime class dictionary)
- gui.browser.BrowserViewWebHandlers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.browser.BrowserViewWebHandlers - **DECLARES_METHOD** -> gui.browser.BrowserViewWebHandlers.fini (Runtime class dictionary)
- gui.browser.BrowserViewWebHandlers - **DECLARES_METHOD** -> gui.browser.BrowserViewWebHandlers.handleCommand (Runtime class dictionary)
- gui.browser.BrowserViewWebHandlers - **DECLARES_METHOD** -> gui.browser.BrowserViewWebHandlers._BrowserViewWebHandlers__onWebEventCallback (Runtime class dictionary)
- gui.browser.BrowserViewWebHandlers - **DECLARES_METHOD** -> gui.browser.BrowserViewWebHandlers._BrowserViewWebHandlers__onWebCommandCallback (Runtime class dictionary)