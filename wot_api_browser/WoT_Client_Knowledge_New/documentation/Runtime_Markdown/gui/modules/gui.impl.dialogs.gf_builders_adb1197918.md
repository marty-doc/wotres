# gui.impl.dialogs.gf_builders

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.dialogs.gf_builders
- **Objects:** 136
- **Updated:** 2026-12-02 11:06:14

## Objects

### gui.impl.dialogs.gf_builders

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/dialogs/gf_builders.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "AcceleratedCrewTrainingDialogBuilder", 
    "AlertBuilder", 
    "BaseDialogBuilder", 
    "BuilderDialogTemplateView", 
    "ButtonPresenter", 
    "ButtonType", 
    "CancelButton", 
    "ConfirmButton", 
    "ConfirmCancelDescriptionDialogBuilder", 
    "ConfirmCancelDialogBuilder", 
    "ConfirmCancelWarningDialogBuilder", 
    "DEFAULT_DIMMER_ALPHA", 
    "DefaultDialogPlaceHolders", 
    "DialogButtons", 
    "DialogTemplateView", 
    "ErrorAlertBuilder", 
    "FullScreenDialogWindowWrapper", 
    "IconPositionLogicEnum", 
    "IconSet", 
    "ImageSubstitution", 
    "InfoDialogBuilder", 
    "ItemIcons", 
    "MoneyBalance", 
    "PassiveXPDialogBuilder", 
    "PyResAccessor", 
    "R", 
    "ResDialogBuilder", 
    "SimpleTextContent", 
    "SimpleTextTitle", 
    "TextWithWarning", 
    "WarningDialogBuilder", 
    "WindowLayer", 
    "absolute_import", 
    "toString", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.AcceleratedCrewTrainingDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.gf_builders.AlertBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setButtonLabel"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.AlertBuilder.setButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.AlertBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.BaseDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_BaseDialogBuilder__backgroundID", 
    "_BaseDialogBuilder__buttons", 
    "_BaseDialogBuilder__description", 
    "_BaseDialogBuilder__dimmerAlpha", 
    "_BaseDialogBuilder__displayFlags", 
    "_BaseDialogBuilder__doBlur", 
    "_BaseDialogBuilder__icon", 
    "_BaseDialogBuilder__layer", 
    "_BaseDialogBuilder__layoutID", 
    "_BaseDialogBuilder__selectedButtonID", 
    "_BaseDialogBuilder__title", 
    "_BaseDialogBuilder__uniqueID", 
    "_extendTemplate", 
    "addButton", 
    "build", 
    "buildView", 
    "getButton", 
    "setBackground", 
    "setBlur", 
    "setDescription", 
    "setDimmerAlpha", 
    "setDisplayFlags", 
    "setFocusedButtonID", 
    "setIcon", 
    "setLayer", 
    "setLayoutID", 
    "setTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.BaseDialogBuilder._extendTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, template)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.addButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.buildView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
}

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.getButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setBlur

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setDimmerAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setDisplayFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *displayFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setFocusedButtonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setLayoutID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.BuilderDialogTemplateView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_closeClickHandler"
  ], 
  "bases": [
    "gui.impl.dialogs.dialog_template.DialogTemplateView"
  ]
}

### gui.impl.dialogs.gf_builders.BuilderDialogTemplateView._closeClickHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.BuilderDialogTemplateView"
}

### gui.impl.dialogs.gf_builders.ButtonPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ButtonPresenter__tooltip", 
    "_getViewModel", 
    "_viewModel", 
    "buttonID", 
    "buttonType", 
    "dispose", 
    "initialize", 
    "isBackportTooltip", 
    "isDisabled", 
    "label", 
    "tooltipFactory", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ButtonPresenter._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter"
}

### gui.impl.dialogs.gf_builders.ButtonPresenter.buttonID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ButtonPresenter.buttonType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ButtonPresenter.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ButtonPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ButtonPresenter.isBackportTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ButtonPresenter.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ButtonPresenter.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ButtonPresenter.tooltipFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ButtonPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter"
}

### gui.impl.dialogs.gf_builders.ButtonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "GHOST", 
    "MAIN", 
    "PRIMARY", 
    "PRIMARY_GREEN", 
    "PRIMARY_RED", 
    "SECONDARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ButtonType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonType"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.CancelButton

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

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ConfirmButton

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

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ConfirmCancelDescriptionDialogBuilder__descriptionMsg", 
    "_extendTemplate", 
    "setDescriptionMsg"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder._extendTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, template)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder.setDescriptionMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "setCancelButtonLabel", 
    "setConfirmButtonLabel"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder.setCancelButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder.setConfirmButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ConfirmCancelWarningDialogBuilder__descriptionMsg", 
    "_ConfirmCancelWarningDialogBuilder__warningMsg", 
    "_extendTemplate", 
    "setDescription", 
    "setDescriptionMsg", 
    "setWarningMsg"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder._extendTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, template)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder.setDescriptionMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder.setWarningMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.dialogs.gf_builders.DEFAULT_DIMMER_ALPHA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.DefaultDialogPlaceHolders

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

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.DefaultDialogPlaceHolders._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DefaultDialogPlaceHolders"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.DialogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.DialogTemplateView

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

### gui.impl.dialogs.gf_builders.DialogTemplateView.VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView._buttonClickHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView._closeClickHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView.addButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonPresenter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView.clearDisplayFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView.dialogUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView.getButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView.getSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, placeHolderName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView.removeBackgroundDimmer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView.setBackgroundDimmerAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alpha)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView.setBackgroundImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView.setDisplayFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView.setFocusedIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView.setSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, placeHolderName, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.ErrorAlertBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.gf_builders.AlertBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_FullScreenDialogWindowWrapper__NOTIFICATIONS_LOCK_KEY", 
    "_FullScreenDialogWindowWrapper__gui", 
    "_FullScreenDialogWindowWrapper__makeNotificationLockKey", 
    "_blur", 
    "_doBlur", 
    "_finalize", 
    "_initialize", 
    "_wrappedView", 
    "createIfNotExist", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper.createIfNotExist

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper.stopWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.gf_builders.IconPositionLogicEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BOTTOMALIGNMENT", 
    "CENTREDANDTHROUGHCONTENT", 
    "MOVECONTENTBELOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.IconPositionLogicEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.IconPositionLogicEnum"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.IconSet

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

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ImageSubstitution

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.dialogs.gf_builders.ImageSubstitution._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ImageSubstitution._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ImageSubstitution object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ImageSubstitution._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ImageSubstitution object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ImageSubstitution.marginBottom

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ImageSubstitution.marginLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ImageSubstitution.marginRight

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ImageSubstitution.marginTop

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ImageSubstitution.placeholder

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ImageSubstitution.resourceID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.dialogs.gf_builders.InfoDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ItemIcons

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

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.MoneyBalance

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_MoneyBalance__WGMAvailableTooltipFactory", 
    "_MoneyBalance__WGMNotAvailableTooltipFactory", 
    "_MoneyBalance__setStats", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_currenciesList", 
    "_finalize", 
    "_initTooltips", 
    "_itemsCache", 
    "_moneyChangeHandler", 
    "_onLoading", 
    "_stats", 
    "_tooltips", 
    "_updateModel", 
    "_wallet", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.MoneyBalance._MoneyBalance__WGMAvailableTooltipFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.MoneyBalance._MoneyBalance__WGMNotAvailableTooltipFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.MoneyBalance._MoneyBalance__setStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.MoneyBalance._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.MoneyBalance._initTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.MoneyBalance._moneyChangeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.dialogs.gf_builders.MoneyBalance._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.MoneyBalance._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.dialogs.gf_builders.MoneyBalance.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.MoneyBalance.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance"
}

### gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_PassiveXPDialogBuilder__descriptionMsg", 
    "_PassiveXPDialogBuilder__iconFrom", 
    "_PassiveXPDialogBuilder__iconTo", 
    "_PassiveXPDialogBuilder__vehsCD", 
    "_extendTemplate", 
    "setDescriptionMsg", 
    "setMessageIconFrom", 
    "setMessageIconTo", 
    "setVehiclesCD"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder._extendTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, template)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder.setDescriptionMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder.setMessageIconFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder.setMessageIconTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder.setVehiclesCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehsCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.dialogs.gf_builders.PyResAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "dyn", 
    "exists", 
    "isValid", 
    "items", 
    "keys", 
    "length", 
    "num", 
    "values"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.dialogs.gf_builders.PyResAccessor.dyn

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dyn(*args, **kwargs)
Overloaded function.

1. dyn(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Return the child node named `attr` (str) or indexed `attr` (int),
without raising if it doesn't exist - check the result's validity
(bool(node)) before using it.

2. dyn(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Return the child node named/indexed `attr`, or `default` (or the
'invalid' node if `default` is None) when no such child exists.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, XML and Game Configuration

### gui.impl.dialogs.gf_builders.PyResAccessor.exists

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

exists(self: _wulf.ResAccessor) -> bool

Return True if this node has an actual resource attached (not just a folder).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.dialogs.gf_builders.PyResAccessor.isValid

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isValid(self: _wulf.ResAccessor) -> bool

Return True if this node is a valid, currently available resource (same as bool()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.dialogs.gf_builders.PyResAccessor.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

items(self: _wulf.ResAccessor) -> list

Return a list of (name, ResAccessor) tuples for every currently
available direct child.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.PyResAccessor.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

keys(self: _wulf.ResAccessor) -> list

Return the list of this node's direct child names.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.dialogs.gf_builders.PyResAccessor.length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

length(self: _wulf.ResAccessor) -> int

Return the number of direct children of this node (same as len()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.dialogs.gf_builders.PyResAccessor.num

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

num(*args, **kwargs)
Overloaded function.

1. num(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Alias for dyn(attr) - access a child whose name is a digit-prefixed
(e.g. numeric) key.

2. num(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Alias for dyn(attr, default) - access a child whose name is a
digit-prefixed (e.g. numeric) key, with a fallback default.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.dialogs.gf_builders.PyResAccessor.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

values(self: _wulf.ResAccessor) -> list

Return a list of ResAccessor for every currently available direct child.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.dialogs.gf_builders.ResDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ResDialogBuilder__showBalance", 
    "_extendTemplate", 
    "setMessagesAndButtons", 
    "setShowBalance"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ResDialogBuilder._extendTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, template)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ResDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ResDialogBuilder.setMessagesAndButtons

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ResDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.ResDialogBuilder.setShowBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.ResDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.gf_builders.SimpleTextContent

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.dialogs.gf_builders.SimpleTextContent._LAYOUT_DYN_ACCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.SimpleTextContent"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.dialogs.gf_builders.SimpleTextTitle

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.dialogs.gf_builders.SimpleTextTitle._LAYOUT_DYN_ACCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.SimpleTextTitle"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.dialogs.gf_builders.TextWithWarning

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "updateText"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Logging and Diagnostics

### gui.impl.dialogs.gf_builders.TextWithWarning._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mainText, warningText, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.TextWithWarning"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Logging and Diagnostics

### gui.impl.dialogs.gf_builders.TextWithWarning.updateText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.gf_builders.TextWithWarning"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Logging and Diagnostics

### gui.impl.dialogs.gf_builders.WarningDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.dialogs.gf_builders.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.dialogs.gf_builders.toString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder - **INHERITS** -> gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder.setDescription (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder.setDescriptionMsg (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder.setWarningMsg (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder._extendTemplate (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ResDialogBuilder - **INHERITS** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ResDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ResDialogBuilder.setShowBalance (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ResDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ResDialogBuilder._extendTemplate (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ResDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ResDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ItemIcons - **INHERITS** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ConfirmButton - **INHERITS** -> gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ImageSubstitution - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ImageSubstitution - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ImageSubstitution._make (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ImageSubstitution - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ImageSubstitution._replace (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ImageSubstitution - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ImageSubstitution._asdict (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.dialogs.gf_builders.ImageSubstitution.marginRight (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.dialogs.gf_builders.ImageSubstitution.placeholder (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.dialogs.gf_builders.ImageSubstitution.resourceID (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.dialogs.gf_builders.ImageSubstitution.marginBottom (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.dialogs.gf_builders.ImageSubstitution.marginLeft (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.dialogs.gf_builders.ImageSubstitution.marginTop (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.AcceleratedCrewTrainingDialogBuilder - **INHERITS** -> gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.BuilderDialogTemplateView - **INHERITS** -> gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.BuilderDialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.BuilderDialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ButtonType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ButtonType - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ButtonType._member_type_ (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DefaultDialogPlaceHolders - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.DefaultDialogPlaceHolders - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DefaultDialogPlaceHolders._initialize (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.InfoDialogBuilder - **INHERITS** -> gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ButtonPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ButtonPresenter - **DECLARES_PROPERTY** -> gui.impl.dialogs.gf_builders.ButtonPresenter.viewModel (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ButtonPresenter - **DECLARES_PROPERTY** -> gui.impl.dialogs.gf_builders.ButtonPresenter.isDisabled (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ButtonPresenter - **DECLARES_PROPERTY** -> gui.impl.dialogs.gf_builders.ButtonPresenter.buttonID (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ButtonPresenter - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ButtonPresenter.dispose (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ButtonPresenter - **DECLARES_PROPERTY** -> gui.impl.dialogs.gf_builders.ButtonPresenter.buttonType (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ButtonPresenter - **DECLARES_PROPERTY** -> gui.impl.dialogs.gf_builders.ButtonPresenter.label (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ButtonPresenter - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ButtonPresenter._getViewModel (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ButtonPresenter - **DECLARES_PROPERTY** -> gui.impl.dialogs.gf_builders.ButtonPresenter.tooltipFactory (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ButtonPresenter - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ButtonPresenter.initialize (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ButtonPresenter - **DECLARES_PROPERTY** -> gui.impl.dialogs.gf_builders.ButtonPresenter.isBackportTooltip (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder - **INHERITS** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder.setConfirmButtonLabel (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder.setCancelButtonLabel (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.IconPositionLogicEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.IconPositionLogicEnum - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.IconPositionLogicEnum._member_type_ (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ErrorAlertBuilder - **INHERITS** -> gui.impl.dialogs.gf_builders.AlertBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.AlertBuilder - **INHERITS** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.AlertBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.AlertBuilder.setButtonLabel (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder.setTitle (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder.setDisplayFlags (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder._extendTemplate (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder.addButton (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder.setBlur (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder.setDimmerAlpha (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder.setDescription (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder.getButton (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder.setLayoutID (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder.setIcon (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder.setLayer (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder.setBackground (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder.build (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder.buildView (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder.setFocusedButtonID (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper._finalize (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper._initialize (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper.createIfNotExist (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper.stopWaiting (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper.wait (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder - **INHERITS** -> gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder.setDescriptionMsg (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder._extendTemplate (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.SimpleTextTitle - **INHERITS** -> gui.impl.dialogs.sub_views.common.simple_text.SimpleText (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.SimpleTextTitle - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.SimpleTextTitle._LAYOUT_DYN_ACCESSOR (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_PROPERTY** -> gui.impl.dialogs.gf_builders.DialogTemplateView.dialogUniqueID (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DialogTemplateView._finalize (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DialogTemplateView.setBackgroundImagePath (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DialogTemplateView.setBackgroundDimmerAlpha (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_PROPERTY** -> gui.impl.dialogs.gf_builders.DialogTemplateView.viewModel (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DialogTemplateView.setDisplayFlags (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DialogTemplateView.addButton (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DialogTemplateView.removeBackgroundDimmer (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DialogTemplateView.VIEW_MODEL (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DialogTemplateView._buttonClickHandler (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DialogTemplateView.getButton (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DialogTemplateView.setSubView (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DialogTemplateView._onLoading (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DialogTemplateView.setFocusedIndex (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DialogTemplateView.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DialogTemplateView.getSubView (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DialogTemplateView.clearDisplayFlags (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.DialogTemplateView._onLoaded (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder - **INHERITS** -> gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder._extendTemplate (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder.setDescriptionMsg (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder.setMessageIconTo (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder.setMessageIconFrom (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder.setVehiclesCD (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.SimpleTextContent - **INHERITS** -> gui.impl.dialogs.sub_views.common.simple_text.SimpleText (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.SimpleTextContent - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.SimpleTextContent._LAYOUT_DYN_ACCESSOR (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.MoneyBalance._finalize (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.MoneyBalance._initTooltips (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.MoneyBalance._onLoading (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance - **DECLARES_PROPERTY** -> gui.impl.dialogs.gf_builders.MoneyBalance.viewModel (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.MoneyBalance.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.MoneyBalance._updateModel (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.MoneyBalance._MoneyBalance__WGMAvailableTooltipFactory (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.MoneyBalance._moneyChangeHandler (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.MoneyBalance._MoneyBalance__setStats (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.MoneyBalance._MoneyBalance__WGMNotAvailableTooltipFactory (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.WarningDialogBuilder - **INHERITS** -> gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.dialogs.gf_builders.IconSet - **INHERITS** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.TextWithWarning - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.TextWithWarning - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.TextWithWarning._onLoading (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.TextWithWarning - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.TextWithWarning.updateText (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.CancelButton - **INHERITS** -> gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.PyResAccessor - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.PyResAccessor - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.PyResAccessor.isValid (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PyResAccessor - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.PyResAccessor.exists (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PyResAccessor - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.PyResAccessor.keys (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PyResAccessor - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.PyResAccessor.dyn (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PyResAccessor - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.PyResAccessor.num (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PyResAccessor - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.PyResAccessor.values (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PyResAccessor - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.PyResAccessor.items (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PyResAccessor - **DECLARES_METHOD** -> gui.impl.dialogs.gf_builders.PyResAccessor.length (Runtime class dictionary)