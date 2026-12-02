# messenger.gui.entry_decorator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.gui.entry_decorator
- **Objects:** 36
- **Updated:** 2026-12-02 11:21:53

## Objects

### messenger.gui.entry_decorator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/entry_decorator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "GUIDecorator", 
    "GUI_FORCED_CLOSE_ON_LOGIN", 
    "IGUIEntry", 
    "IGUIEntryDecorator", 
    "MESSENGER_SCOPE", 
    "_EntriesCollection", 
    "_UnknownGUIEntry", 
    "absolute_import", 
    "defaultdict", 
    "setGUIEntries", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.GUIDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_GUIDecorator__current", 
    "addClientMessage", 
    "channelsCtrl", 
    "clear", 
    "close", 
    "getEntry", 
    "handleKey", 
    "init", 
    "invoke", 
    "isFocused", 
    "setEntry", 
    "show", 
    "switch"
  ], 
  "bases": [
    "messenger.gui.interfaces.IGUIEntryDecorator"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.GUIDecorator._GUIDecorator__current

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.GUIDecorator.addClientMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator"
}

**Additional Topics:** Client-Server Communication, User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.GUIDecorator.channelsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.GUIDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.GUIDecorator.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.GUIDecorator.getEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.GUIDecorator.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.GUIDecorator.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.GUIDecorator.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.GUIDecorator.isFocused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.GUIDecorator.setEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope, entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.GUIDecorator.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.GUIDecorator.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.IGUIEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "addClientMessage", 
    "channelsCtrl", 
    "clear", 
    "close", 
    "handleKey", 
    "init", 
    "invoke", 
    "isFocused", 
    "show"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.IGUIEntry.addClientMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry"
}

**Additional Topics:** Client-Server Communication, User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.IGUIEntry.channelsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.IGUIEntry.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.IGUIEntry.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.IGUIEntry.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.IGUIEntry.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.IGUIEntry.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.IGUIEntry.isFocused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.IGUIEntry.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.IGUIEntryDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getEntry", 
    "setEntry", 
    "switch"
  ], 
  "bases": [
    "messenger.gui.interfaces.IGUIEntry"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.IGUIEntryDecorator.getEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntryDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.IGUIEntryDecorator.setEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope, entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntryDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.IGUIEntryDecorator.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntryDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.MESSENGER_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY", 
    "LOGIN", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator._EntriesCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "collections.defaultdict"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator._UnknownGUIEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.gui.interfaces.IGUIEntry"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.entry_decorator.defaultdict"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.setGUIEntries

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (decorator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.entry_decorator.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

## Relationships

- messenger.gui.entry_decorator.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- messenger.gui.entry_decorator.defaultdict - **DECLARES_METHOD** -> messenger.gui.entry_decorator.defaultdict.copy (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntry - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.entry_decorator.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.entry_decorator.IGUIEntry.addClientMessage (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.entry_decorator.IGUIEntry.invoke (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntry - **DECLARES_PROPERTY** -> messenger.gui.entry_decorator.IGUIEntry.channelsCtrl (Runtime property descriptor)
- messenger.gui.entry_decorator.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.entry_decorator.IGUIEntry.clear (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.entry_decorator.IGUIEntry.show (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.entry_decorator.IGUIEntry.isFocused (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.entry_decorator.IGUIEntry.init (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.entry_decorator.IGUIEntry.handleKey (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.entry_decorator.IGUIEntry.close (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntryDecorator - **INHERITS** -> messenger.gui.interfaces.IGUIEntry (Runtime class __bases__)
- messenger.gui.entry_decorator.IGUIEntryDecorator - **DECLARES_METHOD** -> messenger.gui.entry_decorator.IGUIEntryDecorator.setEntry (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntryDecorator - **DECLARES_METHOD** -> messenger.gui.entry_decorator.IGUIEntryDecorator.getEntry (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntryDecorator - **DECLARES_METHOD** -> messenger.gui.entry_decorator.IGUIEntryDecorator.switch (Runtime class dictionary)
- messenger.gui.entry_decorator.MESSENGER_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.entry_decorator._EntriesCollection - **INHERITS** -> collections.defaultdict (Runtime class __bases__)
- messenger.gui.entry_decorator._UnknownGUIEntry - **INHERITS** -> messenger.gui.interfaces.IGUIEntry (Runtime class __bases__)
- messenger.gui.entry_decorator.GUIDecorator - **INHERITS** -> messenger.gui.interfaces.IGUIEntryDecorator (Runtime class __bases__)
- messenger.gui.entry_decorator.GUIDecorator - **DECLARES_METHOD** -> messenger.gui.entry_decorator.GUIDecorator.addClientMessage (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator - **DECLARES_METHOD** -> messenger.gui.entry_decorator.GUIDecorator.invoke (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator - **DECLARES_PROPERTY** -> messenger.gui.entry_decorator.GUIDecorator.channelsCtrl (Runtime property descriptor)
- messenger.gui.entry_decorator.GUIDecorator - **DECLARES_METHOD** -> messenger.gui.entry_decorator.GUIDecorator.getEntry (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator - **DECLARES_METHOD** -> messenger.gui.entry_decorator.GUIDecorator.clear (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator - **DECLARES_METHOD** -> messenger.gui.entry_decorator.GUIDecorator.show (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator - **DECLARES_METHOD** -> messenger.gui.entry_decorator.GUIDecorator.isFocused (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator - **DECLARES_METHOD** -> messenger.gui.entry_decorator.GUIDecorator.switch (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator - **DECLARES_METHOD** -> messenger.gui.entry_decorator.GUIDecorator.init (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator - **DECLARES_METHOD** -> messenger.gui.entry_decorator.GUIDecorator.setEntry (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator - **DECLARES_METHOD** -> messenger.gui.entry_decorator.GUIDecorator.handleKey (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator - **DECLARES_METHOD** -> messenger.gui.entry_decorator.GUIDecorator.close (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator - **DECLARES_METHOD** -> messenger.gui.entry_decorator.GUIDecorator._GUIDecorator__current (Runtime class dictionary)