# tutorial.gui.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/tutorial.gui.controller
- **Objects:** 96
- **Updated:** 2026-12-02 11:23:10

## Objects

### tutorial.gui.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/gui/controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "ComponentDescr", 
    "EVENT_BUS_SCOPE", 
    "GuiController", 
    "GuiType", 
    "IGuiController", 
    "IGuiImpl", 
    "R", 
    "SoftException", 
    "TUTORIAL_TRIGGER_TYPES", 
    "_COMPONENT_PROPERTY_EFFECTS", 
    "_ComponentViewBinding", 
    "_EFFECT_TYPES", 
    "_Event", 
    "_R_VIEWS_PREFIX", 
    "_TRIGGER_TYPES", 
    "_getComponentDescr", 
    "_getViewFilter", 
    "_isRView", 
    "_logger", 
    "_parseRView", 
    "absolute_import", 
    "events", 
    "g_eventBus", 
    "gui_config", 
    "lfilter", 
    "logging", 
    "partial", 
    "reduce", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.ComponentDescr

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

**Additional Topics:** User Interface

### tutorial.gui.controller.ComponentDescr.ID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.controller.ComponentDescr"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.ComponentDescr._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.ComponentDescr"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.ComponentDescr._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ComponentDescr object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.ComponentDescr"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.ComponentDescr._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ComponentDescr object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.ComponentDescr"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.ComponentDescr.path

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.controller.ComponentDescr"
}

**Additional Topics:** User Interface, Equipment and Consumables, File System and Packages

### tutorial.gui.controller.ComponentDescr.viewId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.controller.ComponentDescr"
}

**Additional Topics:** User Interface

### tutorial.gui.controller.ComponentDescr.viewType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.controller.ComponentDescr"
}

**Additional Topics:** User Interface

### tutorial.gui.controller.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### tutorial.gui.controller.GuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "_GuiController__addImplsListeners", 
    "_GuiController__descriptions", 
    "_GuiController__doHideEffect", 
    "_GuiController__doSetComponentProps", 
    "_GuiController__doShowEffect", 
    "_GuiController__getClientTrigger", 
    "_GuiController__getComponentViewID", 
    "_GuiController__guiImpls", 
    "_GuiController__hintsWithClientTriggers", 
    "_GuiController__onComponentDisposed", 
    "_GuiController__onComponentFound", 
    "_GuiController__onComponentFoundHandlers", 
    "_GuiController__onEffectCompleted", 
    "_GuiController__onGuiInited", 
    "_GuiController__onTriggerActivated", 
    "_GuiController__removeImplsListeners", 
    "_GuiController__setDescriptions", 
    "_GuiController__setEnabled", 
    "_GuiController__setTriggers", 
    "_GuiController__tryToSetupGui", 
    "_componentProps", 
    "_componentViewBindings", 
    "_components", 
    "_config", 
    "_getGui", 
    "_isEnabled", 
    "_pendingComponentAnimations", 
    "_validate", 
    "clear", 
    "clearTriggers", 
    "closeInteractiveHint", 
    "fini", 
    "getFoundComponentsIDs", 
    "getViewTutorialID", 
    "init", 
    "playComponentAnimation", 
    "setComponentProps", 
    "setCriteria", 
    "setHintsWithClientTriggers", 
    "setTriggers", 
    "setViewCriteria", 
    "setup", 
    "setupViewContextHints", 
    "showInteractiveHint", 
    "stopComponentAnimation"
  ], 
  "bases": [
    "skeletons.tutorial.IGuiController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController._GuiController__addImplsListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### tutorial.gui.controller.GuiController._GuiController__doHideEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, effectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController._GuiController__doSetComponentProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, props)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.GuiController._GuiController__doShowEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, effectType, effectData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController._GuiController__getClientTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController._GuiController__getComponentViewID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** User Interface

### tutorial.gui.controller.GuiController._GuiController__onComponentDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.GuiController._GuiController__onComponentFound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, componentID, viewTutorialID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.GuiController._GuiController__onEffectCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, effectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController._GuiController__onGuiInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController._GuiController__onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, triggerType, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController._GuiController__removeImplsListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### tutorial.gui.controller.GuiController._GuiController__setDescriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController._GuiController__setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController._GuiController__setTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, triggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController._GuiController__tryToSetupGui

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController._getGui

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### tutorial.gui.controller.GuiController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController.clearTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController.closeInteractiveHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController.getFoundComponentsIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.GuiController.getViewTutorialID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.GuiController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProviders)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController.playComponentAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, animType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** User Interface, Animation, Equipment and Consumables

### tutorial.gui.controller.GuiController.setComponentProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, props)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.GuiController.setCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController.setHintsWithClientTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientTriggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController.setTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, triggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController.setViewCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, viewUniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.GuiController.setup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController.setupViewContextHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### tutorial.gui.controller.GuiController.showInteractiveHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiController.stopComponentAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, animType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.GuiController"
}

**Additional Topics:** User Interface, Animation, Equipment and Consumables

### tutorial.gui.controller.GuiType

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

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.GuiType._member_type_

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
  "owner_class": "tutorial.gui.controller.GuiType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### tutorial.gui.controller.IGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "clear", 
    "clearTriggers", 
    "closeInteractiveHint", 
    "fini", 
    "getFoundComponentsIDs", 
    "getViewTutorialID", 
    "init", 
    "playComponentAnimation", 
    "setComponentProps", 
    "setCriteria", 
    "setHintsWithClientTriggers", 
    "setTriggers", 
    "setViewCriteria", 
    "setup", 
    "setupViewContextHints", 
    "showInteractiveHint", 
    "stopComponentAnimation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiController.clearTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiController.closeInteractiveHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiController.getFoundComponentsIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.IGuiController.getViewTutorialID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.IGuiController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProviders)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiController.playComponentAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, animType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

**Additional Topics:** User Interface, Animation, Equipment and Consumables

### tutorial.gui.controller.IGuiController.setComponentProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, props)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.IGuiController.setCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiController.setHintsWithClientTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientTriggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiController.setTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, triggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiController.setViewCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, viewUniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.IGuiController.setup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiController.setupViewContextHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### tutorial.gui.controller.IGuiController.showInteractiveHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiController.stopComponentAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, animType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiController"
}

**Additional Topics:** User Interface, Animation, Equipment and Consumables

### tutorial.gui.controller.IGuiImpl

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

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiImpl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiImpl.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiImpl.hideEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiImpl.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiImpl.setCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiImpl.setDescriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiImpl.setSystemEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### tutorial.gui.controller.IGuiImpl.setTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, triggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiImpl.setViewCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, viewUniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.IGuiImpl.showEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### tutorial.gui.controller.IGuiImpl.supportedViewTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller.IGuiImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### tutorial.gui.controller.SoftException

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### tutorial.gui.controller.TUTORIAL_TRIGGER_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "CLICK_OUTSIDE_TYPE", 
    "CLICK_TYPE", 
    "DISABLED", 
    "ENABLED", 
    "ENABLED_CHANGE", 
    "ESCAPE", 
    "VISIBLE_CHANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller._ComponentViewBinding

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "actualUniqueName", 
    "alias", 
    "desiredUniqueName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### tutorial.gui.controller._EFFECT_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "DISPLAY", 
    "ENABLED", 
    "HINT", 
    "OVERLAY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### tutorial.gui.controller._Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "IMPORTANT_HINT_SHOWING", 
    "ON_ANIMATION_COMPLETE", 
    "ON_COMPONENT_FOUND", 
    "ON_COMPONENT_LOST", 
    "ON_TRIGGER_ACTIVATED", 
    "START_TRAINING", 
    "STOP_TRAINING", 
    "UPDATE_TUTORIAL_HINTS", 
    "getState"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### tutorial.gui.controller._Event.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.controller._Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### tutorial.gui.controller._R_VIEWS_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

R.views.

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller._TRIGGER_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "CLICK_OUTSIDE_TYPE", 
    "CLICK_TYPE", 
    "DISABLED", 
    "ENABLED", 
    "ENABLED_CHANGE", 
    "ESCAPE", 
    "VISIBLE_CHANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller._getComponentDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (componentID, cfgItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller._getViewFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (supportedTypes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller._isRView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### tutorial.gui.controller._parseRView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (view)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.gui.controller.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.partial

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

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.reduce

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.gui.controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- tutorial.gui.controller.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.controller.ComponentDescr - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- tutorial.gui.controller.ComponentDescr - **DECLARES_METHOD** -> tutorial.gui.controller.ComponentDescr._make (Runtime class dictionary)
- tutorial.gui.controller.ComponentDescr - **DECLARES_PROPERTY** -> tutorial.gui.controller.ComponentDescr.viewId (Runtime property descriptor)
- tutorial.gui.controller.ComponentDescr - **DECLARES_METHOD** -> tutorial.gui.controller.ComponentDescr._replace (Runtime class dictionary)
- tutorial.gui.controller.ComponentDescr - **DECLARES_METHOD** -> tutorial.gui.controller.ComponentDescr._asdict (Runtime class dictionary)
- tutorial.gui.controller.ComponentDescr - **DECLARES_PROPERTY** -> tutorial.gui.controller.ComponentDescr.path (Runtime property descriptor)
- tutorial.gui.controller.ComponentDescr - **DECLARES_PROPERTY** -> tutorial.gui.controller.ComponentDescr.ID (Runtime property descriptor)
- tutorial.gui.controller.ComponentDescr - **DECLARES_PROPERTY** -> tutorial.gui.controller.ComponentDescr.viewType (Runtime property descriptor)
- tutorial.gui.controller - **IMPORTS** -> typing (Runtime module namespace reference)
- tutorial.gui.controller._ComponentViewBinding - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.controller.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- tutorial.gui.controller.GuiController - **INHERITS** -> skeletons.tutorial.IGuiController (Runtime class __bases__)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._GuiController__onGuiInited (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._GuiController__onComponentDisposed (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._validate (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._GuiController__getComponentViewID (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController.fini (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController.setCriteria (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController.playComponentAnimation (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController.setupViewContextHints (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._GuiController__setDescriptions (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._GuiController__setEnabled (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController.clearTriggers (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._GuiController__onTriggerActivated (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._GuiController__getClientTrigger (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._GuiController__doSetComponentProps (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController.init (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._GuiController__addImplsListeners (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._GuiController__removeImplsListeners (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._GuiController__tryToSetupGui (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController.setComponentProps (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController.setTriggers (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController.setHintsWithClientTriggers (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController.setViewCriteria (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController.closeInteractiveHint (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController.showInteractiveHint (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._GuiController__onComponentFound (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._GuiController__onEffectCompleted (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController.getFoundComponentsIDs (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._GuiController__doShowEffect (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController.stopComponentAnimation (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController.getViewTutorialID (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController.setup (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._GuiController__doHideEffect (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._getGui (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController.clear (Runtime class dictionary)
- tutorial.gui.controller.GuiController - **DECLARES_METHOD** -> tutorial.gui.controller.GuiController._GuiController__setTriggers (Runtime class dictionary)
- tutorial.gui.controller - **IMPORTS** -> logging (Runtime module namespace reference)
- tutorial.gui.controller.GuiType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- tutorial.gui.controller.GuiType - **DECLARES_METHOD** -> tutorial.gui.controller.GuiType._member_type_ (Runtime class dictionary)
- tutorial.gui.controller._TRIGGER_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.controller._Event - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- tutorial.gui.controller._Event - **DECLARES_METHOD** -> tutorial.gui.controller._Event.getState (Runtime class dictionary)
- tutorial.gui.controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- tutorial.gui.controller - **IMPORTS** -> tutorial.doc_loader.gui_config (Runtime module namespace reference)
- tutorial.gui.controller.IGuiController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.controller.IGuiController - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiController.setComponentProps (Runtime class dictionary)
- tutorial.gui.controller.IGuiController - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiController.setTriggers (Runtime class dictionary)
- tutorial.gui.controller.IGuiController - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiController.setViewCriteria (Runtime class dictionary)
- tutorial.gui.controller.IGuiController - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiController.closeInteractiveHint (Runtime class dictionary)
- tutorial.gui.controller.IGuiController - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiController.fini (Runtime class dictionary)
- tutorial.gui.controller.IGuiController - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiController.showInteractiveHint (Runtime class dictionary)
- tutorial.gui.controller.IGuiController - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiController.setCriteria (Runtime class dictionary)
- tutorial.gui.controller.IGuiController - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiController.playComponentAnimation (Runtime class dictionary)
- tutorial.gui.controller.IGuiController - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiController.setupViewContextHints (Runtime class dictionary)
- tutorial.gui.controller.IGuiController - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiController.getFoundComponentsIDs (Runtime class dictionary)
- tutorial.gui.controller.IGuiController - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiController.stopComponentAnimation (Runtime class dictionary)
- tutorial.gui.controller.IGuiController - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiController.clearTriggers (Runtime class dictionary)
- tutorial.gui.controller.IGuiController - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiController.getViewTutorialID (Runtime class dictionary)
- tutorial.gui.controller.IGuiController - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiController.setup (Runtime class dictionary)
- tutorial.gui.controller.IGuiController - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiController.init (Runtime class dictionary)
- tutorial.gui.controller.IGuiController - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiController.setHintsWithClientTriggers (Runtime class dictionary)
- tutorial.gui.controller.IGuiController - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiController.clear (Runtime class dictionary)
- tutorial.gui.controller.TUTORIAL_TRIGGER_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.controller._EFFECT_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.controller.IGuiImpl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.controller.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiImpl.hideEffect (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiImpl.setTriggers (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiImpl.setViewCriteria (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiImpl.clear (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiImpl.supportedViewTypes (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiImpl.isInited (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiImpl.fini (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiImpl.setCriteria (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiImpl.setSystemEnabled (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiImpl.setDescriptions (Runtime class dictionary)
- tutorial.gui.controller.IGuiImpl - **DECLARES_METHOD** -> tutorial.gui.controller.IGuiImpl.showEffect (Runtime class dictionary)
- tutorial.gui.controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)