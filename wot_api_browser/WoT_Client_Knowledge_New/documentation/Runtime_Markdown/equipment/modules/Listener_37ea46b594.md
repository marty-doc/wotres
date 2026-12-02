# Listener

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Listener
- **Objects:** 16
- **Updated:** 2026-12-02 10:56:59

## Objects

### Listener

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/Listener.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FunctionListeners", 
    "Listenable", 
    "_ListenerDispatch", 
    "_ListenerFunc", 
    "_Listeners", 
    "absolute_import", 
    "copy", 
    "weakref"
  ]
}

**Additional Topics:** Events and Handlers

### Listener.FunctionListeners

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "append", 
    "remove", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### Listener.FunctionListeners.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Listener.FunctionListeners"
}

**Additional Topics:** Events and Handlers

### Listener.FunctionListeners.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Listener.FunctionListeners"
}

**Additional Topics:** Events and Handlers

### Listener.FunctionListeners.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Listener.FunctionListeners"
}

**Additional Topics:** Events and Handlers

### Listener.Listenable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "addListener", 
    "removeListener"
  ], 
  "bases": []
}

**Additional Topics:** Events and Handlers

### Listener.Listenable.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Listener.Listenable"
}

**Additional Topics:** Events and Handlers

### Listener.Listenable.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Listener.Listenable"
}

**Additional Topics:** Events and Handlers

### Listener._ListenerDispatch

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": []
}

**Additional Topics:** Events and Handlers

### Listener._ListenerFunc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "alive", 
    "get", 
    "matches"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### Listener._ListenerFunc.alive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Listener._ListenerFunc"
}

**Additional Topics:** Events and Handlers

### Listener._ListenerFunc.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Listener._ListenerFunc"
}

**Additional Topics:** Events and Handlers

### Listener._ListenerFunc.matches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Listener._ListenerFunc"
}

**Additional Topics:** Events and Handlers

### Listener._Listeners

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addListener", 
    "removeListener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### Listener._Listeners.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Listener._Listeners"
}

**Additional Topics:** Events and Handlers

### Listener._Listeners.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Listener._Listeners"
}

**Additional Topics:** Events and Handlers

## Relationships

- Listener._Listeners - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Listener._Listeners - **DECLARES_METHOD** -> Listener._Listeners.addListener (Runtime class dictionary)
- Listener._Listeners - **DECLARES_METHOD** -> Listener._Listeners.removeListener (Runtime class dictionary)
- Listener.Listenable - **DECLARES_METHOD** -> Listener.Listenable.addListener (Runtime class dictionary)
- Listener.Listenable - **DECLARES_METHOD** -> Listener.Listenable.removeListener (Runtime class dictionary)
- Listener - **IMPORTS** -> weakref (Runtime module namespace reference)
- Listener.FunctionListeners - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Listener.FunctionListeners - **DECLARES_METHOD** -> Listener.FunctionListeners.reset (Runtime class dictionary)
- Listener.FunctionListeners - **DECLARES_METHOD** -> Listener.FunctionListeners.remove (Runtime class dictionary)
- Listener.FunctionListeners - **DECLARES_METHOD** -> Listener.FunctionListeners.append (Runtime class dictionary)
- Listener - **IMPORTS** -> copy (Runtime module namespace reference)
- Listener._ListenerFunc - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Listener._ListenerFunc - **DECLARES_METHOD** -> Listener._ListenerFunc.get (Runtime class dictionary)
- Listener._ListenerFunc - **DECLARES_METHOD** -> Listener._ListenerFunc.matches (Runtime class dictionary)
- Listener._ListenerFunc - **DECLARES_METHOD** -> Listener._ListenerFunc.alive (Runtime class dictionary)