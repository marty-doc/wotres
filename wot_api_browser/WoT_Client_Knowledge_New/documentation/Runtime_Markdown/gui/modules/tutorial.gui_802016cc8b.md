# tutorial.gui

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/tutorial.gui
- **Objects:** 68
- **Updated:** 2026-12-02 11:23:08

## Objects

### tutorial.gui

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/gui/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ComponentDescr", 
    "Event", 
    "GUIDispatcher", 
    "GUIProxy", 
    "GUI_EFFECT_NAME", 
    "GuiType", 
    "IGuiImpl", 
    "IntEnum", 
    "LOG_ERROR", 
    "Scaleform", 
    "absolute_import", 
    "commands", 
    "controller", 
    "impl", 
    "typing", 
    "unique"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.ComponentDescr

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ComponentDescr(ID, viewType, viewId, path)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ID", 
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "path", 
    "viewId", 
    "viewType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### tutorial.gui.ComponentDescr.ID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.ComponentDescr"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.gui.ComponentDescr._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.ComponentDescr"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.gui.ComponentDescr._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ComponentDescr object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.ComponentDescr"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.gui.ComponentDescr._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ComponentDescr object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.ComponentDescr"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.gui.ComponentDescr.path

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.ComponentDescr"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages

### tutorial.gui.ComponentDescr.viewId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.ComponentDescr"
}

### tutorial.gui.ComponentDescr.viewType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.ComponentDescr"
}

### tutorial.gui.GUIDispatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "clearGUI", 
    "findGUI", 
    "refuseTraining", 
    "setDisabled", 
    "start", 
    "startTraining", 
    "stop", 
    "stopTraining"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIDispatcher.clearGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIDispatcher"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIDispatcher.findGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIDispatcher"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIDispatcher.refuseTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### tutorial.gui.GUIDispatcher.setDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, disabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIDispatcher"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIDispatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loader)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIDispatcher"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIDispatcher.startTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsID, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### tutorial.gui.GUIDispatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIDispatcher"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIDispatcher.stopTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### tutorial.gui.GUIProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "clear", 
    "closePopUps", 
    "closeView", 
    "findItem", 
    "fini", 
    "getDispatcher", 
    "getGuiRoot", 
    "getItemsOnScene", 
    "getSceneID", 
    "goToScene", 
    "hideWaiting", 
    "init", 
    "invokeCommand", 
    "isEffectRunning", 
    "isGuiDialogDisplayed", 
    "isTutorialDialogDisplayed", 
    "isTutorialWindowDisplayed", 
    "isViewPresent", 
    "loadConfig", 
    "lock", 
    "playEffect", 
    "release", 
    "reloadConfig", 
    "setDispatcher", 
    "show", 
    "showI18nMessage", 
    "showMessage", 
    "showServiceMessage", 
    "showWaiting", 
    "stopEffect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.closePopUps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.findItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.getDispatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.getGuiRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.getItemsOnScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.getSceneID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.goToScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.hideWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.invokeCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.isEffectRunning

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.GUIProxy.isGuiDialogDisplayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.isTutorialDialogDisplayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dialogID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.isTutorialWindowDisplayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.isViewPresent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.loadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### tutorial.gui.GUIProxy.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.playEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectName, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.GUIProxy.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.reloadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### tutorial.gui.GUIProxy.setDispatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dispatcher)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.showI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.showMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.showServiceMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, msgTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.showWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.GUIProxy.stopEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.GUIProxy"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.GUI_EFFECT_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "PLAY_ANIMATION", 
    "SET_CRITERIA", 
    "SET_ITEM_PROPS", 
    "SET_TRIGGER", 
    "SET_VIEW_CRITERIA", 
    "SHOW_DIALOG", 
    "SHOW_HINT", 
    "SHOW_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.GuiType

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

### tutorial.gui.GuiType._member_type_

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
  "owner_class": "tutorial.gui.GuiType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### tutorial.gui.IGuiImpl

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

### tutorial.gui.IGuiImpl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.IGuiImpl.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.IGuiImpl.hideEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.IGuiImpl"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.IGuiImpl.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.IGuiImpl.setCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.IGuiImpl.setDescriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.IGuiImpl.setSystemEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### tutorial.gui.IGuiImpl.setTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, triggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.IGuiImpl.setViewCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, viewUniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.IGuiImpl.showEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.IGuiImpl"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.IGuiImpl.supportedViewTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.IntEnum._member_type_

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
  "owner_class": "tutorial.gui.IntEnum"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### tutorial.gui.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.unique

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumeration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- tutorial.gui.GUI_EFFECT_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui - **IMPORTS** -> tutorial.gui.commands (Runtime module namespace reference)
- tutorial.gui.GUIDispatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.GUIDispatcher - **DECLARES_METHOD** -> tutorial.gui.GUIDispatcher.clearGUI (Runtime class dictionary)
- tutorial.gui.GUIDispatcher - **DECLARES_METHOD** -> tutorial.gui.GUIDispatcher.refuseTraining (Runtime class dictionary)
- tutorial.gui.GUIDispatcher - **DECLARES_METHOD** -> tutorial.gui.GUIDispatcher.stop (Runtime class dictionary)
- tutorial.gui.GUIDispatcher - **DECLARES_METHOD** -> tutorial.gui.GUIDispatcher.start (Runtime class dictionary)
- tutorial.gui.GUIDispatcher - **DECLARES_METHOD** -> tutorial.gui.GUIDispatcher.startTraining (Runtime class dictionary)
- tutorial.gui.GUIDispatcher - **DECLARES_METHOD** -> tutorial.gui.GUIDispatcher.setDisabled (Runtime class dictionary)
- tutorial.gui.GUIDispatcher - **DECLARES_METHOD** -> tutorial.gui.GUIDispatcher.findGUI (Runtime class dictionary)
- tutorial.gui.GUIDispatcher - **DECLARES_METHOD** -> tutorial.gui.GUIDispatcher.stopTraining (Runtime class dictionary)
- tutorial.gui.ComponentDescr - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- tutorial.gui.ComponentDescr - **DECLARES_METHOD** -> tutorial.gui.ComponentDescr._make (Runtime class dictionary)
- tutorial.gui.ComponentDescr - **DECLARES_PROPERTY** -> tutorial.gui.ComponentDescr.viewId (Runtime property descriptor)
- tutorial.gui.ComponentDescr - **DECLARES_METHOD** -> tutorial.gui.ComponentDescr._replace (Runtime class dictionary)
- tutorial.gui.ComponentDescr - **DECLARES_METHOD** -> tutorial.gui.ComponentDescr._asdict (Runtime class dictionary)
- tutorial.gui.ComponentDescr - **DECLARES_PROPERTY** -> tutorial.gui.ComponentDescr.path (Runtime property descriptor)
- tutorial.gui.ComponentDescr - **DECLARES_PROPERTY** -> tutorial.gui.ComponentDescr.ID (Runtime property descriptor)
- tutorial.gui.ComponentDescr - **DECLARES_PROPERTY** -> tutorial.gui.ComponentDescr.viewType (Runtime property descriptor)
- tutorial.gui.GuiType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- tutorial.gui.GuiType - **DECLARES_METHOD** -> tutorial.gui.GuiType._member_type_ (Runtime class dictionary)
- tutorial.gui - **IMPORTS** -> tutorial.gui.controller (Runtime module namespace reference)
- tutorial.gui - **IMPORTS** -> tutorial.gui.Scaleform (Runtime module namespace reference)
- tutorial.gui.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- tutorial.gui.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- tutorial.gui.IntEnum - **DECLARES_METHOD** -> tutorial.gui.IntEnum._member_type_ (Runtime class dictionary)
- tutorial.gui - **IMPORTS** -> typing (Runtime module namespace reference)
- tutorial.gui.IGuiImpl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.IGuiImpl.hideEffect (Runtime class dictionary)
- tutorial.gui.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.IGuiImpl.setTriggers (Runtime class dictionary)
- tutorial.gui.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.IGuiImpl.setViewCriteria (Runtime class dictionary)
- tutorial.gui.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.IGuiImpl.clear (Runtime class dictionary)
- tutorial.gui.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.IGuiImpl.supportedViewTypes (Runtime class dictionary)
- tutorial.gui.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.IGuiImpl.isInited (Runtime class dictionary)
- tutorial.gui.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.IGuiImpl.fini (Runtime class dictionary)
- tutorial.gui.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.IGuiImpl.setCriteria (Runtime class dictionary)
- tutorial.gui.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.IGuiImpl.setSystemEnabled (Runtime class dictionary)
- tutorial.gui.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.IGuiImpl.setDescriptions (Runtime class dictionary)
- tutorial.gui.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.IGuiImpl.showEffect (Runtime class dictionary)
- tutorial.gui - **IMPORTS** -> Event (Runtime module namespace reference)
- tutorial.gui - **IMPORTS** -> tutorial.gui.impl (Runtime module namespace reference)
- tutorial.gui.GUIProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.show (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.lock (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.getDispatcher (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.fini (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.showServiceMessage (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.stopEffect (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.closePopUps (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.isGuiDialogDisplayed (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.showWaiting (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.isTutorialDialogDisplayed (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.isEffectRunning (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.init (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.loadConfig (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.invokeCommand (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.getSceneID (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.setDispatcher (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.showI18nMessage (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.reloadConfig (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.closeView (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.playEffect (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.isViewPresent (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.goToScene (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.getGuiRoot (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.clear (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.isTutorialWindowDisplayed (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.getItemsOnScene (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.release (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.showMessage (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.findItem (Runtime class dictionary)
- tutorial.gui.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.GUIProxy.hideWaiting (Runtime class dictionary)