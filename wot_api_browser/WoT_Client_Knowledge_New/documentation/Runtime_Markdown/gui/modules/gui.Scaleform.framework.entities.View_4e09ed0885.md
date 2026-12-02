# gui.Scaleform.framework.entities.View

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.entities.View
- **Objects:** 83
- **Updated:** 2026-12-02 11:03:23

## Objects

### gui.Scaleform.framework.entities.View

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/entities/View.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AbstractViewMeta", 
    "BigWorld", 
    "EntityState", 
    "FocusEvent", 
    "ITutorialLoader", 
    "SequenceIDGenerator", 
    "SoftException", 
    "UIFrameworkImpl", 
    "View", 
    "ViewInterface", 
    "ViewKey", 
    "ViewKeyDynamic", 
    "ViewSoundExtension", 
    "_ViewKey", 
    "_logger", 
    "_view_id_generator", 
    "absolute_import", 
    "dependency", 
    "hints_layout", 
    "logging", 
    "namedtuple", 
    "typing", 
    "uniprof"
  ]
}

### gui.Scaleform.framework.entities.View.AbstractViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "onFocusIn"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.framework.entities.View.AbstractViewMeta.onFocusIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.AbstractViewMeta"
}

### gui.Scaleform.framework.entities.View.EntityState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CREATED", 
    "CREATING", 
    "DISPOSED", 
    "DISPOSING", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.View.FocusEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "COMPONENT_FOCUSED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.framework.entities.View.ITutorialLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "gui", 
    "hintsManager", 
    "init", 
    "isRunning", 
    "isTutorialStopped", 
    "refuse", 
    "run", 
    "stop", 
    "tutorial", 
    "tutorialID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.gui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.hintsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.isRunning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.isTutorialStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.refuse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.run

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.ITutorialLoader.tutorialID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ITutorialLoader"
}

### gui.Scaleform.framework.entities.View.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.View.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.SequenceIDGenerator"
}

### gui.Scaleform.framework.entities.View.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.SequenceIDGenerator"
}

### gui.Scaleform.framework.entities.View.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.SequenceIDGenerator"
}

### gui.Scaleform.framework.entities.View.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.SequenceIDGenerator"
}

### gui.Scaleform.framework.entities.View.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.SequenceIDGenerator"
}

### gui.Scaleform.framework.entities.View.SoftException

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

### gui.Scaleform.framework.entities.View.UIFrameworkImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "GUI_IMPL", 
    "SCALEFORM", 
    "UNDEFINED", 
    "WULF_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.View.View

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__tutorialLoader", 
    "_destroy", 
    "_populate", 
    "alias", 
    "canBeClosed", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "initSoundManager", 
    "isViewModal", 
    "isVisible", 
    "key", 
    "layer", 
    "onFocusIn", 
    "setCurrentScope", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "setupContextHints", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "viewScope"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta", 
    "gui.Scaleform.framework.entities.view_interface.ViewInterface"
  ]
}

### gui.Scaleform.framework.entities.View.View._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.alias

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.getCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.getSubContainersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.getUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.initSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundSpace)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.framework.entities.View.View.isViewModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.key

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.onFocusIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.setCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.setParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.setUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.setupContextHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.framework.entities.View.View.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.View.viewScope

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.View"
}

### gui.Scaleform.framework.entities.View.ViewInterface

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "alias", 
    "getAlias", 
    "getCurrentScope", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "isViewModal", 
    "key", 
    "layer", 
    "setAlias", 
    "setCurrentScope", 
    "setUniqueName", 
    "settings", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "viewScope"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.View.ViewInterface.alias

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.getAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.getCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.getSubContainersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.getUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.isViewModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.key

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.setAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.setCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.setUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.framework.entities.View.ViewInterface.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewInterface.viewScope

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewInterface"
}

### gui.Scaleform.framework.entities.View.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.Scaleform.framework.entities.View.ViewKeyDynamic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View.ViewKey"
  ]
}

### gui.Scaleform.framework.entities.View.ViewSoundExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ViewSoundExtension__commonSoundManagers", 
    "destroySoundManager", 
    "initSoundManager", 
    "soundManager", 
    "startSoundSpace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.View.ViewSoundExtension.destroySoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.framework.entities.View.ViewSoundExtension.initSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.framework.entities.View.ViewSoundExtension.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.framework.entities.View.ViewSoundExtension.startSoundSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View.ViewSoundExtension"
}

### gui.Scaleform.framework.entities.View._ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ViewKey(alias, name)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alias", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.framework.entities.View._ViewKey._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View._ViewKey"
}

### gui.Scaleform.framework.entities.View._ViewKey._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ViewKey object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View._ViewKey"
}

### gui.Scaleform.framework.entities.View._ViewKey._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ViewKey object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.View._ViewKey"
}

### gui.Scaleform.framework.entities.View._ViewKey.alias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View._ViewKey"
}

### gui.Scaleform.framework.entities.View._ViewKey.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.View._ViewKey"
}

### gui.Scaleform.framework.entities.View._logger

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

### gui.Scaleform.framework.entities.View._view_id_generator

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_SequenceIDGenerator__lowBound", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__sequenceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__highBound", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ids_generators.SequenceIDGenerator"
}

### gui.Scaleform.framework.entities.View.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.framework.entities.View - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.entities.View.ITutorialLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.ITutorialLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.ITutorialLoader.refuse (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ITutorialLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.ITutorialLoader.isRunning (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ITutorialLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.ITutorialLoader.gui (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ITutorialLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.ITutorialLoader.stop (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ITutorialLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.ITutorialLoader.tutorialID (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ITutorialLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.ITutorialLoader.fini (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ITutorialLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.ITutorialLoader.init (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ITutorialLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.ITutorialLoader.hintsManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ITutorialLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.ITutorialLoader.run (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ITutorialLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ITutorialLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.ITutorialLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.View - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.View - **INHERITS** -> gui.Scaleform.framework.entities.view_interface.ViewInterface (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.View - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.View.setSettings (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.View.getUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.View.getParentWindow (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.View.isVisible (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.View.layer (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.View - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.View.setCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.View.setUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.View._populate (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.View.setupContextHints (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.View.key (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.View - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.View.initSoundManager (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.View.canBeClosed (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.View.viewScope (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.View - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.View.isViewModal (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.View.settings (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.View - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.View.onFocusIn (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.View.uniqueName (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.View - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.View.alias (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.View - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.View.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.View.soundManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.View - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.View.uiImpl (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.View - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.View._destroy (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.View.setParentWindow (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.View - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.View.getSubContainersSettings (Runtime class dictionary)
- gui.Scaleform.framework.entities.View - **EXPOSES_RUNTIME_INSTANCE** -> ids_generators.SequenceIDGenerator (Instance found in module global namespace)
- gui.Scaleform.framework.entities.View.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewInterface - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.ViewInterface - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.ViewInterface.layer (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewInterface - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.ViewInterface.getUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewInterface - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.ViewInterface.setCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewInterface - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.ViewInterface.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewInterface - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.ViewInterface.alias (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewInterface - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.ViewInterface.key (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewInterface - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.ViewInterface.viewScope (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewInterface - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.ViewInterface.soundManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewInterface - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.ViewInterface.isViewModal (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewInterface - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.ViewInterface.settings (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewInterface - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.ViewInterface.setAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewInterface - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.ViewInterface.uniqueName (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewInterface - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.ViewInterface.setUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewInterface - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.ViewInterface.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewInterface - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.ViewInterface.uiImpl (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.ViewInterface - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.ViewInterface.getSubContainersSettings (Runtime class dictionary)
- gui.Scaleform.framework.entities.View - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.framework.entities.View.ViewKeyDynamic - **INHERITS** -> gui.Scaleform.framework.entities.View.ViewKey (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.EntityState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.View - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- gui.Scaleform.framework.entities.View.ViewSoundExtension - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.ViewSoundExtension - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.ViewSoundExtension.destroySoundManager (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewSoundExtension - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.ViewSoundExtension.initSoundManager (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewSoundExtension - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.ViewSoundExtension.startSoundSpace (Runtime class dictionary)
- gui.Scaleform.framework.entities.View.ViewSoundExtension - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View.ViewSoundExtension.soundManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.View.FocusEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.UIFrameworkImpl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.AbstractViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.entities.View.AbstractViewMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View.AbstractViewMeta.onFocusIn (Runtime class dictionary)
- gui.Scaleform.framework.entities.View - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.framework.entities.View - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.framework.entities.View.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.Scaleform.framework.entities.View._ViewKey - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.framework.entities.View._ViewKey - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View._ViewKey._replace (Runtime class dictionary)
- gui.Scaleform.framework.entities.View._ViewKey - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View._ViewKey._make (Runtime class dictionary)
- gui.Scaleform.framework.entities.View._ViewKey - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View._ViewKey.alias (Runtime property descriptor)
- gui.Scaleform.framework.entities.View._ViewKey - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.View._ViewKey._asdict (Runtime class dictionary)
- gui.Scaleform.framework.entities.View._ViewKey - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.View._ViewKey.name (Runtime property descriptor)
- gui.Scaleform.framework.entities.View - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.framework.entities.View - **IMPORTS** -> gui.doc_loaders.hints_layout (Runtime module namespace reference)