# gui.impl.dialogs.dialog_template

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.dialogs.dialog_template
- **Objects:** 91
- **Updated:** 2026-12-02 11:06:12

## Objects

### gui.impl.dialogs.dialog_template

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/dialogs/dialog_template.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseFocusPresenter", 
    "DEFAULT_DIMMER_ALPHA", 
    "DialogButtons", 
    "DialogTemplateFocusingSystem", 
    "DialogTemplatePlaceHolderViewModel", 
    "DialogTemplateView", 
    "DialogTemplateViewModel", 
    "FullScreenDialogBaseView", 
    "IAppLoader", 
    "R", 
    "ViewSettings", 
    "ViewStatus", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialog_template.BaseFocusPresenter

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
    "focusElementCount", 
    "updateFocusIndex"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialog_template.BaseFocusPresenter.updateFocusIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.BaseFocusPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialog_template.DEFAULT_DIMMER_ALPHA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialog_template.DialogButtons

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

### gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_DialogTemplateFocusingSystem__buttonFocusing", 
    "_DialogTemplateFocusingSystem__currentFocusIndex", 
    "_DialogTemplateFocusingSystem__dialogTemplateViewModel", 
    "_DialogTemplateFocusingSystem__indexShifting", 
    "_DialogTemplateFocusingSystem__isStarted", 
    "_DialogTemplateFocusingSystem__maxIndex", 
    "_DialogTemplateFocusingSystem__next", 
    "_DialogTemplateFocusingSystem__presenters", 
    "_DialogTemplateFocusingSystem__setFocus", 
    "_DialogTemplateFocusingSystem__tabPressHandler", 
    "addFocusPresenter", 
    "dispose", 
    "setFocusingIndex", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backwards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__setFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presenter, globalIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__tabPressHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem.addFocusPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presenter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem.setFocusingIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getPlaceHolder", 
    "getResourceID", 
    "setPlaceHolder", 
    "setResourceID"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel.getPlaceHolder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel.getResourceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel.setPlaceHolder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel.setResourceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView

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

### gui.impl.dialogs.dialog_template.DialogTemplateView.VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView._buttonClickHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView._closeClickHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.addButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonPresenter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.clearDisplayFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.dialogUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.getButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.getSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, placeHolderName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.removeBackgroundDimmer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.setBackgroundDimmerAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alpha)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.setBackgroundImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.setDisplayFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.setFocusedIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.setSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, placeHolderName, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "DEFAULT", 
    "ESCAPE", 
    "_initialize", 
    "focus", 
    "getBackground", 
    "getButtons", 
    "getButtonsType", 
    "getDimmerAlpha", 
    "getDisplayFlags", 
    "getDisplayFlagsType", 
    "getFocusType", 
    "getPlaceHolders", 
    "getPlaceHoldersType", 
    "onButtonClicked", 
    "onCloseClicked", 
    "setBackground", 
    "setButtons", 
    "setDimmerAlpha", 
    "setDisplayFlags", 
    "setPlaceHolders"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.focus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getButtonsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getDimmerAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getDisplayFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getDisplayFlagsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getFocusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getPlaceHolders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getPlaceHoldersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setDimmerAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setDisplayFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setPlaceHolders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel"
}

### gui.impl.dialogs.dialog_template.FullScreenDialogBaseView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BLUEPRINTS_CONVERSION", 
    "_FullScreenDialogBaseView__event", 
    "_FullScreenDialogBaseView__result", 
    "_FullScreenDialogBaseView__scope", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdditionalData", 
    "_setResult", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.dialogs.dialog_template.FullScreenDialogBaseView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.FullScreenDialogBaseView"
}

### gui.impl.dialogs.dialog_template.FullScreenDialogBaseView._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.FullScreenDialogBaseView"
}

### gui.impl.dialogs.dialog_template.FullScreenDialogBaseView._setResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.FullScreenDialogBaseView"
}

### gui.impl.dialogs.dialog_template.FullScreenDialogBaseView.stopWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.FullScreenDialogBaseView"
}

### gui.impl.dialogs.dialog_template.FullScreenDialogBaseView.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.FullScreenDialogBaseView"
}

### gui.impl.dialogs.dialog_template.IAppLoader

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

### gui.impl.dialogs.dialog_template.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.dialogs.dialog_template.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template.R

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

### gui.impl.dialogs.dialog_template.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.dialogs.dialog_template.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template.ViewSettings"
}

### gui.impl.dialogs.dialog_template.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.dialog_template.ViewSettings"
}

### gui.impl.dialogs.dialog_template.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.dialog_template.ViewSettings"
}

### gui.impl.dialogs.dialog_template.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.dialog_template.ViewSettings"
}

### gui.impl.dialogs.dialog_template.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template.ViewSettings"
}

### gui.impl.dialogs.dialog_template.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.dialog_template.ViewSettings"
}

### gui.impl.dialogs.dialog_template.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Relationships

- gui.impl.dialogs.dialog_template.FullScreenDialogBaseView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.FullScreenDialogBaseView._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.FullScreenDialogBaseView.stopWaiting (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.FullScreenDialogBaseView._getAdditionalData (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.FullScreenDialogBaseView._setResult (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.FullScreenDialogBaseView.wait (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.BaseFocusPresenter - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.BaseFocusPresenter - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.BaseFocusPresenter.updateFocusIndex (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template.DialogTemplateView.dialogUniqueID (Runtime property descriptor)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateView._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateView.setBackgroundImagePath (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateView.setBackgroundDimmerAlpha (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template.DialogTemplateView.viewModel (Runtime property descriptor)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateView.setDisplayFlags (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateView.addButton (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateView.removeBackgroundDimmer (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateView.VIEW_MODEL (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateView._buttonClickHandler (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateView.getButton (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateView.setSubView (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateView._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateView.setFocusedIndex (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateView.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateView.getSubView (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateView.clearDisplayFlags (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateView._onLoaded (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel.getResourceID (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel.setResourceID (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel.setPlaceHolder (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel.getPlaceHolder (Runtime class dictionary)
- gui.impl.dialogs.dialog_template - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__setFocus (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem.setFocusingIndex (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem.addFocusPresenter (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem.dispose (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__tabPressHandler (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem.start (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__next (Runtime class dictionary)
- gui.impl.dialogs.dialog_template - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.dialogs.dialog_template.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.dialogs.dialog_template.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.dialogs.dialog_template.ViewSettings - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.ViewSettings.clear (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template.ViewSettings.flags (Runtime property descriptor)
- gui.impl.dialogs.dialog_template.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.dialogs.dialog_template.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template.ViewSettings.model (Runtime property descriptor)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getButtons (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getDisplayFlagsType (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getPlaceHolders (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setDisplayFlags (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template.DialogTemplateViewModel.focus (Runtime property descriptor)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getDimmerAlpha (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getBackground (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setDimmerAlpha (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setButtons (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getDisplayFlags (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getButtonsType (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setBackground (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getFocusType (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getPlaceHoldersType (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setPlaceHolders (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.fini (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.init (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template.IAppLoader.destroyBattle (Runtime class dictionary)