# gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view
- **Objects:** 24
- **Updated:** 2026-12-02 11:11:26

## Objects

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/dialogs/base_crew_dialog_template_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseCrewDialogTemplateView", 
    "CREW_SOUND_OVERLAY_SPACE", 
    "DialogTemplateView"
  ]
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView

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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView._closeClickHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.CREW_SOUND_OVERLAY_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_DialogTemplateView__appLoader", 
    "_DialogTemplateView__buttonPresenters", 
    "_DialogTemplateView__focusingSystem", 
    "_DialogTemplateView__uniqueID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buttonClickHandler", 
    "_closeClickHandler", 
    "_finalize", 
    "_onLoaded", 
    "_onLoading", 
    "_subViews", 
    "addButton", 
    "clearDisplayFlags", 
    "createToolTipContent", 
    "dialogUniqueID", 
    "getButton", 
    "getSubView", 
    "removeBackgroundDimmer", 
    "setBackgroundDimmerAlpha", 
    "setBackgroundImagePath", 
    "setDisplayFlags", 
    "setFocusedIndex", 
    "setSubView", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._buttonClickHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._closeClickHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.addButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonPresenter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.clearDisplayFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.dialogUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.getButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.getSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, placeHolderName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.removeBackgroundDimmer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setBackgroundDimmerAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alpha)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setBackgroundImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setDisplayFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setFocusedIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, placeHolderName, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

## Relationships

- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.dialogUniqueID (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setBackgroundImagePath (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setBackgroundDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setDisplayFlags (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.addButton (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.removeBackgroundDimmer (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._buttonClickHandler (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.getButton (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setSubView (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setFocusedIndex (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.getSubView (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.clearDisplayFlags (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView - **INHERITS** -> gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView._closeClickHandler (Runtime class dictionary)