# gui.impl.lobby.crew.free_skill_confirmation_dialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.free_skill_confirmation_dialog
- **Objects:** 53
- **Updated:** 2026-12-02 11:11:29

## Objects

### gui.impl.lobby.crew.free_skill_confirmation_dialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/free_skill_confirmation_dialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseCrewDialogTemplateView", 
    "CancelButton", 
    "ConfirmButton", 
    "FreeSkillConfirmationDialog", 
    "IAppLoader", 
    "IItemsCache", 
    "IconSet", 
    "ImageSubstitution", 
    "Placeholder", 
    "R", 
    "SimpleTextContent", 
    "SimpleTextTitle", 
    "backport", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.BaseCrewDialogTemplateView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_closeClickHandler", 
    "_isClosed"
  ], 
  "bases": [
    "gui.impl.dialogs.dialog_template.DialogTemplateView"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.BaseCrewDialogTemplateView._closeClickHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.BaseCrewDialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.CancelButton

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ConfirmButton

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.FreeSkillConfirmationDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_FreeSkillConfirmationDialog__appLoader", 
    "_FreeSkillConfirmationDialog__skill", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.FreeSkillConfirmationDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.FreeSkillConfirmationDialog"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader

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

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IconSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ImageSubstitution(resourceID, placeholder, marginTop, marginRight, marginBottom, marginLeft)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "marginBottom", 
    "marginLeft", 
    "marginRight", 
    "marginTop", 
    "placeholder", 
    "resourceID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ImageSubstitution object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ImageSubstitution object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.marginBottom

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.marginLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.marginRight

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.marginTop

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.placeholder

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.resourceID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.free_skill_confirmation_dialog.Placeholder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CONTENT", 
    "FOOTER", 
    "ICON", 
    "TITLE", 
    "TOP_RIGHT", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.Placeholder._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.Placeholder"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.free_skill_confirmation_dialog.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.free_skill_confirmation_dialog.SimpleTextContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LAYOUT_DYN_ACCESSOR", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.common.simple_text.SimpleText"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.free_skill_confirmation_dialog.SimpleTextContent._LAYOUT_DYN_ACCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.SimpleTextContent"
}

**Additional Topics:** User Interface, XML and Game Configuration, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.free_skill_confirmation_dialog.SimpleTextTitle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LAYOUT_DYN_ACCESSOR", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.common.simple_text.SimpleText"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.free_skill_confirmation_dialog.SimpleTextTitle._LAYOUT_DYN_ACCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.SimpleTextTitle"
}

**Additional Topics:** User Interface, XML and Game Configuration, Equipment and Consumables, Localization and Text

## Relationships

- gui.impl.lobby.crew.free_skill_confirmation_dialog.ConfirmButton - **INHERITS** -> gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.BaseCrewDialogTemplateView - **INHERITS** -> gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.BaseCrewDialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.BaseCrewDialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution._make (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution._replace (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution._asdict (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.marginRight (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.placeholder (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.resourceID (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.marginBottom (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.marginLeft (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.marginTop (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.CancelButton - **INHERITS** -> gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.SimpleTextTitle - **INHERITS** -> gui.impl.dialogs.sub_views.common.simple_text.SimpleText (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.SimpleTextTitle - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.SimpleTextTitle._LAYOUT_DYN_ACCESSOR (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.SimpleTextContent - **INHERITS** -> gui.impl.dialogs.sub_views.common.simple_text.SimpleText (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.SimpleTextContent - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.SimpleTextContent._LAYOUT_DYN_ACCESSOR (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.FreeSkillConfirmationDialog - **INHERITS** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.FreeSkillConfirmationDialog - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.FreeSkillConfirmationDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IconSet - **INHERITS** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.Placeholder - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.Placeholder - **DECLARES_METHOD** -> gui.impl.lobby.crew.free_skill_confirmation_dialog.Placeholder._initialize (Runtime class dictionary)