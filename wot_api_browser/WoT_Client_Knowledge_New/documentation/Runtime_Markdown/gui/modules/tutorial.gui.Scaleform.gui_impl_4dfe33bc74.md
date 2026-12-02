# tutorial.gui.Scaleform.gui_impl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/tutorial.gui.Scaleform.gui_impl
- **Objects:** 63
- **Updated:** 2026-12-02 11:23:09

## Objects

### tutorial.gui.Scaleform.gui_impl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/gui/Scaleform/gui_impl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "Event", 
    "EventManager", 
    "GuiGlobalSpaceID", 
    "GuiType", 
    "IAppLoader", 
    "IGuiImpl", 
    "ScaleformGuiImpl", 
    "absolute_import", 
    "defaultdict", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.Event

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

### tutorial.gui.Scaleform.gui_impl.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.gui_impl.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.gui_impl.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.gui_impl.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.gui_impl.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.gui_impl.GuiGlobalSpaceID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_LOADING", 
    "LOBBY", 
    "LOGIN", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.GuiType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "SCALEFORM", 
    "UNDEFINED", 
    "WULF", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.GuiType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.GuiType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### tutorial.gui.Scaleform.gui_impl.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IGuiImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "clear", 
    "fini", 
    "hideEffect", 
    "isInited", 
    "setCriteria", 
    "setDescriptions", 
    "setSystemEnabled", 
    "setTriggers", 
    "setViewCriteria", 
    "showEffect", 
    "supportedViewTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.hideEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.setCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.setDescriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.setSystemEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.setTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, triggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.setViewCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, viewUniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.showEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.supportedViewTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_ScaleformGuiImpl__appLoader", 
    "_ScaleformGuiImpl__onBeforeEnterSpace", 
    "_ScaleformGuiImpl__onComponentDisposed", 
    "_ScaleformGuiImpl__onComponentFound", 
    "_ScaleformGuiImpl__onEffectCompleted", 
    "_ScaleformGuiImpl__onProxyCreated", 
    "_ScaleformGuiImpl__onTriggerActivated", 
    "_ScaleformGuiImpl__setProxy", 
    "clear", 
    "fini", 
    "hideEffect", 
    "isInited", 
    "setCriteria", 
    "setDescriptions", 
    "setSystemEnabled", 
    "setTriggers", 
    "setViewCriteria", 
    "showEffect", 
    "supportedViewTypes"
  ], 
  "bases": [
    "tutorial.gui.IGuiImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onBeforeEnterSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onComponentDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onComponentFound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, viewTutorialId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onEffectCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, effectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onProxyCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, triggerId, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__setProxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.hideEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setDescriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setSystemEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, triggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setViewCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, viewUniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.showEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.supportedViewTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.defaultdict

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### tutorial.gui.Scaleform.gui_impl.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.defaultdict"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- tutorial.gui.Scaleform.gui_impl.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- tutorial.gui.Scaleform.gui_impl.defaultdict - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.defaultdict.copy (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **INHERITS** -> tutorial.gui.IGuiImpl (Runtime class __bases__)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onProxyCreated (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.isInited (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setTriggers (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.hideEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onBeforeEnterSpace (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.supportedViewTypes (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setCriteria (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onTriggerActivated (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onEffectCompleted (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onComponentDisposed (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setViewCriteria (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setSystemEnabled (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setDescriptions (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__setProxy (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.showEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onComponentFound (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.GuiType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- tutorial.gui.Scaleform.gui_impl.GuiType - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.GuiType._member_type_ (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- tutorial.gui.Scaleform.gui_impl.GuiGlobalSpaceID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.gui_impl.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.gui_impl.EventManager - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.gui_impl.EventManager.hasAnyListener (Runtime property descriptor)
- tutorial.gui.Scaleform.gui_impl.EventManager - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.EventManager.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.EventManager - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.EventManager.register (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl - **IMPORTS** -> typing (Runtime module namespace reference)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.changeSpace (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.getWaitingWorker (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.createBattle (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.switchAccountEntity (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.attachCursor (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.getAppStateID (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.createLobby (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.detachCursor (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.showLobby (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.getSpaceID (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.syncCursor (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.destroyLobby (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.getDefBattleApp (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.init (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.getApp (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.handleKey (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IAppLoader.destroyBattle (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IGuiImpl.hideEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IGuiImpl.setTriggers (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IGuiImpl.setViewCriteria (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IGuiImpl.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IGuiImpl.supportedViewTypes (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IGuiImpl.isInited (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IGuiImpl.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IGuiImpl.setCriteria (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IGuiImpl.setSystemEnabled (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IGuiImpl.setDescriptions (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.IGuiImpl.showEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- tutorial.gui.Scaleform.gui_impl.Event - **DECLARES_METHOD** -> tutorial.gui.Scaleform.gui_impl.Event.clear (Runtime class dictionary)