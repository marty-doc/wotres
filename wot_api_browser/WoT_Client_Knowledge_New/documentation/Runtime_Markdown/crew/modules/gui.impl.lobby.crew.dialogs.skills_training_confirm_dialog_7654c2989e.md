# gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog
- **Objects:** 45
- **Updated:** 2026-12-02 11:11:27

## Objects

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/dialogs/skills_training_confirm_dialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CancelButton", 
    "ConfirmButton", 
    "DialogTemplateView", 
    "R", 
    "SkillModel", 
    "SkillsTrainingConfirmDialog", 
    "SkillsTrainingConfirmDialogModel", 
    "getTankmanSkill", 
    "skillSimpleModelSetup"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.CancelButton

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

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.ConfirmButton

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

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView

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

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._buttonClickHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._closeClickHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.addButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonPresenter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.clearDisplayFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.dialogUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.getButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.getSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, placeHolderName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.removeBackgroundDimmer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setBackgroundDimmerAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alpha)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setBackgroundImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setDisplayFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setFocusedIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, placeHolderName, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getBattleBooster", 
    "getIsIrrelevant", 
    "getIsZero", 
    "setBattleBooster", 
    "setIsIrrelevant", 
    "setIsZero"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_simple_model.SkillSimpleModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.getBattleBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.getIsIrrelevant

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.getIsZero

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.setBattleBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.setIsIrrelevant

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.setIsZero

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_SkillsTrainingConfirmDialog__availableSkillsData", 
    "_SkillsTrainingConfirmDialog__isClosed", 
    "_SkillsTrainingConfirmDialog__skillsList", 
    "_SkillsTrainingConfirmDialog__skillsRole", 
    "_SkillsTrainingConfirmDialog__tankman", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_closeClickHandler", 
    "_getAdditionalData", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.dialogs.dialog_template.DialogTemplateView"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog.VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog._closeClickHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getSkillsList", 
    "getSkillsListType", 
    "setSkillsList"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.dialogs.dialog_template_view_model.DialogTemplateViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel.getSkillsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel.getSkillsListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel.setSkillsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.getTankmanSkill

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.skillSimpleModelSetup

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables

## Relationships

- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.ConfirmButton - **INHERITS** -> gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog - **INHERITS** -> gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog.VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog._closeClickHandler (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_simple_model.SkillSimpleModel (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.setIsIrrelevant (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.setBattleBooster (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.getBattleBooster (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.setIsZero (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.getIsZero (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.getIsIrrelevant (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.CancelButton - **INHERITS** -> gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.dialogUniqueID (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setBackgroundImagePath (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setBackgroundDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setDisplayFlags (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.addButton (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.removeBackgroundDimmer (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._buttonClickHandler (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.getButton (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setSubView (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setFocusedIndex (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.getSubView (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.clearDisplayFlags (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel - **INHERITS** -> gui.impl.gen.view_models.views.dialogs.dialog_template_view_model.DialogTemplateViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel.getSkillsListType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel.getSkillsList (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel.setSkillsList (Runtime class dictionary)