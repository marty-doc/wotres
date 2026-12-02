# gui.impl.pub.dialog_window

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.pub.dialog_window
- **Objects:** 238
- **Updated:** 2026-12-02 11:14:14

## Objects

### gui.impl.pub.dialog_window

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/pub/dialog_window.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "AsyncEvent", 
    "AsyncReturn", 
    "AsyncScope", 
    "BrokenPromiseError", 
    "CONST_CONTAINER", 
    "CachedBlur", 
    "DialogButtonModel", 
    "DialogButtons", 
    "DialogContent", 
    "DialogDecorator", 
    "DialogFlags", 
    "DialogResult", 
    "DialogViewMixin", 
    "DialogWindow", 
    "DialogWindowModel", 
    "IGuiLoader", 
    "R", 
    "SingleDialogResult", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "Window", 
    "WindowFlags", 
    "WindowSettings", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "namedtuple", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.pub.dialog_window.AsyncEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

### gui.impl.pub.dialog_window.AsyncEvent._cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.AsyncEvent"
}

### gui.impl.pub.dialog_window.AsyncEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.AsyncEvent"
}

### gui.impl.pub.dialog_window.AsyncEvent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.AsyncEvent"
}

### gui.impl.pub.dialog_window.AsyncEvent.is_set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.AsyncEvent"
}

### gui.impl.pub.dialog_window.AsyncEvent.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.AsyncEvent"
}

### gui.impl.pub.dialog_window.AsyncEvent.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.AsyncEvent"
}

### gui.impl.pub.dialog_window.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.impl.pub.dialog_window.AsyncScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "registerObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.dialog_window.AsyncScope.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.AsyncScope"
}

### gui.impl.pub.dialog_window.AsyncScope.registerObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.AsyncScope"
}

### gui.impl.pub.dialog_window.BrokenPromiseError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.impl.pub.dialog_window.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.dialog_window.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.CONST_CONTAINER"
}

### gui.impl.pub.dialog_window.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.CONST_CONTAINER"
}

### gui.impl.pub.dialog_window.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.CONST_CONTAINER"
}

### gui.impl.pub.dialog_window.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.CONST_CONTAINER"
}

### gui.impl.pub.dialog_window.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.CONST_CONTAINER"
}

### gui.impl.pub.dialog_window.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.CONST_CONTAINER"
}

### gui.impl.pub.dialog_window.CachedBlur

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.dialog_window.CachedBlur._CachedBlur__updateRects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur"
}

### gui.impl.pub.dialog_window.CachedBlur.addRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur"
}

### gui.impl.pub.dialog_window.CachedBlur.changeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur"
}

### gui.impl.pub.dialog_window.CachedBlur.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur"
}

### gui.impl.pub.dialog_window.CachedBlur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur"
}

### gui.impl.pub.dialog_window.CachedBlur.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur"
}

### gui.impl.pub.dialog_window.CachedBlur.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur"
}

### gui.impl.pub.dialog_window.CachedBlur.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur"
}

### gui.impl.pub.dialog_window.CachedBlur.removeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur"
}

### gui.impl.pub.dialog_window.DialogButtonModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BTN_CANCEL", 
    "BTN_PURCHASE", 
    "BTN_RESEARCH", 
    "BTN_SUBMIT", 
    "_initialize", 
    "getDoSetFocus", 
    "getIcon", 
    "getIconAfterText", 
    "getIsEnabled", 
    "getLabel", 
    "getName", 
    "getRawLabel", 
    "getSoundDown", 
    "getTooltipBody", 
    "getTooltipHeader", 
    "onClicked", 
    "setDoSetFocus", 
    "setIcon", 
    "setIconAfterText", 
    "setIsEnabled", 
    "setLabel", 
    "setName", 
    "setRawLabel", 
    "setSoundDown", 
    "setTooltipBody", 
    "setTooltipHeader"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.pub.dialog_window.DialogButtonModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.getDoSetFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.getIconAfterText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.getRawLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.getSoundDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.getTooltipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.getTooltipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.setDoSetFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.setIconAfterText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.setRawLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.setSoundDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.setTooltipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtonModel.setTooltipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel"
}

### gui.impl.pub.dialog_window.DialogButtons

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

### gui.impl.pub.dialog_window.DialogContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.pub.dialog_window.DialogDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "balanceContent", 
    "bottomContent"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.pub.dialog_window.DialogDecorator._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, balanceContent, bottomContent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogDecorator"
}

### gui.impl.pub.dialog_window.DialogDecorator.balanceContent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.DialogDecorator"
}

### gui.impl.pub.dialog_window.DialogDecorator.bottomContent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.DialogDecorator"
}

### gui.impl.pub.dialog_window.DialogFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "TOP_FULLSCREEN_WINDOW", 
    "TOP_WINDOW", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.dialog_window.DialogResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DialogResult(result, data)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "result"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.pub.dialog_window.DialogResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogResult"
}

### gui.impl.pub.dialog_window.DialogResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DialogResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogResult"
}

### gui.impl.pub.dialog_window.DialogResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DialogResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogResult"
}

### gui.impl.pub.dialog_window.DialogResult.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.DialogResult"
}

### gui.impl.pub.dialog_window.DialogResult.result

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.DialogResult"
}

### gui.impl.pub.dialog_window.DialogViewMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_DialogViewMixin__event", 
    "_DialogViewMixin__result", 
    "_DialogViewMixin__scope", 
    "_dispose", 
    "_getAdditionalData", 
    "_sendDialogResult", 
    "wait"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.dialog_window.DialogViewMixin._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogViewMixin"
}

### gui.impl.pub.dialog_window.DialogViewMixin._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogViewMixin"
}

### gui.impl.pub.dialog_window.DialogViewMixin._sendDialogResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogViewMixin"
}

### gui.impl.pub.dialog_window.DialogViewMixin.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogViewMixin"
}

### gui.impl.pub.dialog_window.DialogWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_DialogWindow__blur", 
    "_DialogWindow__buttonToFocus", 
    "_DialogWindow__event", 
    "_DialogWindow__focusInited", 
    "_DialogWindow__result", 
    "_DialogWindow__scope", 
    "_addButton", 
    "_finalize", 
    "_getButton", 
    "_getResultData", 
    "_initialize", 
    "_onButtonClick", 
    "_onClosed", 
    "_onFocus", 
    "_removeAllButtons", 
    "_setAnimationHighlight", 
    "_setBackgroundImage", 
    "_setButtonEnabled", 
    "_setIconHighlight", 
    "_setPreset", 
    "_setShowSoundId", 
    "bottomContentViewModel", 
    "contentViewModel", 
    "gui", 
    "viewModel", 
    "wait"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.pub.dialog_window.DialogWindow._addButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow._getButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow._getResultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow._onButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow._removeAllButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow._setAnimationHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow._setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow._setButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow._setIconHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow._setPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow._setShowSoundId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow.bottomContentViewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow.contentViewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindowModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_initialize", 
    "buttons", 
    "getAnimationHighlight", 
    "getBackgroundImage", 
    "getButtonsType", 
    "getFormattedTitle", 
    "getHasBalance", 
    "getHasBottomContent", 
    "getIcon", 
    "getIconHighlight", 
    "getIsTitleFmtArgsNamed", 
    "getPreset", 
    "getShowSoundId", 
    "getTitle", 
    "getTitleArgs", 
    "getTitleFmtArgs", 
    "onBtnClicked", 
    "onClosed", 
    "setAnimationHighlight", 
    "setBackgroundImage", 
    "setFormattedTitle", 
    "setHasBalance", 
    "setHasBottomContent", 
    "setIcon", 
    "setIconHighlight", 
    "setIsTitleFmtArgsNamed", 
    "setPreset", 
    "setShowSoundId", 
    "setTitle", 
    "setTitleArgs", 
    "setTitleFmtArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.pub.dialog_window.DialogWindowModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.buttons

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.getAnimationHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.getBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.getButtonsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.getFormattedTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.getHasBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.getHasBottomContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.getIconHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.getIsTitleFmtArgsNamed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.getShowSoundId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.getTitleArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.getTitleFmtArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.setAnimationHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.setFormattedTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.setHasBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.setHasBottomContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.setIconHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.setIsTitleFmtArgsNamed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.setPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.setShowSoundId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.setTitleArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.setTitleFmtArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.dialog_window.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.R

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

**Additional Topics:** XML and Game Configuration

### gui.impl.pub.dialog_window.SingleDialogResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SingleDialogResult(busy, result)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "busy", 
    "result"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.pub.dialog_window.SingleDialogResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.SingleDialogResult"
}

### gui.impl.pub.dialog_window.SingleDialogResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SingleDialogResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.SingleDialogResult"
}

### gui.impl.pub.dialog_window.SingleDialogResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SingleDialogResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.SingleDialogResult"
}

### gui.impl.pub.dialog_window.SingleDialogResult.busy

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.SingleDialogResult"
}

### gui.impl.pub.dialog_window.SingleDialogResult.result

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.SingleDialogResult"
}

### gui.impl.pub.dialog_window.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.dialog_window.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.ViewFlags"
}

### gui.impl.pub.dialog_window.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.pub.dialog_window.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl"
}

### gui.impl.pub.dialog_window.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl"
}

### gui.impl.pub.dialog_window.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl"
}

### gui.impl.pub.dialog_window.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl"
}

### gui.impl.pub.dialog_window.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl"
}

### gui.impl.pub.dialog_window.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl"
}

### gui.impl.pub.dialog_window.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl"
}

### gui.impl.pub.dialog_window.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl"
}

### gui.impl.pub.dialog_window.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl"
}

### gui.impl.pub.dialog_window.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl"
}

### gui.impl.pub.dialog_window.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl"
}

### gui.impl.pub.dialog_window.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl"
}

### gui.impl.pub.dialog_window.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl"
}

### gui.impl.pub.dialog_window.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl"
}

### gui.impl.pub.dialog_window.ViewSettings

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

### gui.impl.pub.dialog_window.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.ViewSettings"
}

### gui.impl.pub.dialog_window.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.ViewSettings"
}

### gui.impl.pub.dialog_window.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.ViewSettings"
}

### gui.impl.pub.dialog_window.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.ViewSettings"
}

### gui.impl.pub.dialog_window.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.ViewSettings"
}

### gui.impl.pub.dialog_window.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.ViewSettings"
}

### gui.impl.pub.dialog_window.Window

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "_Window__attachToContent", 
    "_Window__attachToDecorator", 
    "_Window__detachFromContent", 
    "_Window__detachFromDecorator", 
    "_Window__em", 
    "_Window__isFocused", 
    "_Window__isReady", 
    "_Window__isShown", 
    "_Window__onContentStatusChanged", 
    "_Window__onDecoratorStatusChanged", 
    "_Window__showingStatus", 
    "_Window__windowStatus", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cPositionChanged", 
    "_cReady", 
    "_cResized", 
    "_cShowingStatusChanged", 
    "_cWindowStatusChanged", 
    "_finalize", 
    "_getDecoratorViewModel", 
    "_initialize", 
    "_onContentReady", 
    "_onContentReleased", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onFocus", 
    "_onHidden", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "canBeClosed", 
    "checkWindowFlags", 
    "content", 
    "decorator", 
    "destroy", 
    "getName", 
    "globalPosition", 
    "hide", 
    "isFocused", 
    "isHidden", 
    "isModal", 
    "isReady", 
    "layer", 
    "load", 
    "modalityFlag", 
    "onFocusChanged", 
    "onPositionChanged", 
    "onReady", 
    "onShowingStatusChanged", 
    "onSizeChanged", 
    "onStatusChanged", 
    "parent", 
    "position", 
    "reload", 
    "resetLayer", 
    "setContent", 
    "setDecorator", 
    "setLayer", 
    "setParent", 
    "show", 
    "showingStatus", 
    "size", 
    "stateFlag", 
    "tryFocus", 
    "typeFlag", 
    "uniqueID", 
    "windowFlags", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### gui.impl.pub.dialog_window.Window._Window__attachToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._Window__attachToDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._Window__detachFromContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._Window__detachFromDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._Window__onContentStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._Window__onDecoratorStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._cPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._cResized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._cWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._getDecoratorViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._onContentReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.checkWindowFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.globalPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.isModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.modalityFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.resetLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.setDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, decorator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.setLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.setParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.size

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.stateFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.tryFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.typeFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.windowFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.windowStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.dialog_window.WindowSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_WindowSettings__proxy", 
    "areaID", 
    "clear", 
    "content", 
    "decorator", 
    "flags", 
    "layer", 
    "name", 
    "ownerViewID", 
    "parent", 
    "proxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.dialog_window.WindowSettings.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window.WindowSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window.WindowSettings.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window.WindowSettings.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window.WindowSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window.WindowSettings.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window.WindowSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window.WindowSettings.ownerViewID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window.WindowSettings.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window.WindowSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window._logger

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

### gui.impl.pub.dialog_window.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.pub.dialog_window.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.pub.dialog_window.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.pub.dialog_window.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.pub.dialog_window.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.dialog_window.ViewFlags - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.pub.dialog_window.AsyncEvent - **INHERITS** -> wg_async.AsyncObject (Runtime class __bases__)
- gui.impl.pub.dialog_window.AsyncEvent - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.AsyncEvent.set (Runtime class dictionary)
- gui.impl.pub.dialog_window.AsyncEvent - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.AsyncEvent.clear (Runtime class dictionary)
- gui.impl.pub.dialog_window.AsyncEvent - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.AsyncEvent._cancel (Runtime class dictionary)
- gui.impl.pub.dialog_window.AsyncEvent - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.AsyncEvent.is_set (Runtime class dictionary)
- gui.impl.pub.dialog_window.AsyncEvent - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.AsyncEvent.destroy (Runtime class dictionary)
- gui.impl.pub.dialog_window.AsyncEvent - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.AsyncEvent.wait (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.pub.dialog_window.DialogResult - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogResult._make (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogResult - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogResult._replace (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogResult - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogResult._asdict (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogResult - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.DialogResult.data (Runtime property descriptor)
- gui.impl.pub.dialog_window.DialogResult - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.DialogResult.result (Runtime property descriptor)
- gui.impl.pub.dialog_window - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.pub.dialog_window.DialogWindowModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.getTitleFmtArgs (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.setTitle (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.setFormattedTitle (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.getTitleArgs (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.setHasBottomContent (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.getShowSoundId (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.getBackgroundImage (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.getPreset (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.setHasBalance (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.DialogWindowModel.buttons (Runtime property descriptor)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.setShowSoundId (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.setBackgroundImage (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.setPreset (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.getFormattedTitle (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.getIsTitleFmtArgsNamed (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.setIconHighlight (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.setTitleArgs (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.getTitle (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.getHasBottomContent (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.setTitleFmtArgs (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.getIcon (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.setIcon (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel._initialize (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.getAnimationHighlight (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.getButtonsType (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.setIsTitleFmtArgsNamed (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.setAnimationHighlight (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.getIconHighlight (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindowModel.getHasBalance (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogContent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.pub.dialog_window.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.dialog_window.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.dialog_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.pub.dialog_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.pub.dialog_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.pub.dialog_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.pub.dialog_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.pub.dialog_window.IGuiLoader - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.pub.dialog_window.IGuiLoader - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.IGuiLoader.init (Runtime class dictionary)
- gui.impl.pub.dialog_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.pub.dialog_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.pub.dialog_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.pub.dialog_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.dialog_window.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.WindowSettings.layer (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.WindowSettings.name (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.WindowSettings.parent (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.WindowSettings.clear (Runtime class dictionary)
- gui.impl.pub.dialog_window.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.WindowSettings.ownerViewID (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.WindowSettings.content (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.WindowSettings.flags (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.WindowSettings.proxy (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.WindowSettings.decorator (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.WindowSettings.areaID (Runtime property descriptor)
- gui.impl.pub.dialog_window.DialogDecorator - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.pub.dialog_window.DialogDecorator - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.DialogDecorator.bottomContent (Runtime property descriptor)
- gui.impl.pub.dialog_window.DialogDecorator - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.DialogDecorator.balanceContent (Runtime property descriptor)
- gui.impl.pub.dialog_window.DialogDecorator - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogDecorator._onLoading (Runtime class dictionary)
- gui.impl.pub.dialog_window.CachedBlur - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.dialog_window.CachedBlur - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.CachedBlur.addRect (Runtime class dictionary)
- gui.impl.pub.dialog_window.CachedBlur - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.CachedBlur.enable (Runtime class dictionary)
- gui.impl.pub.dialog_window.CachedBlur - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.impl.pub.dialog_window.CachedBlur - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.CachedBlur.removeRect (Runtime class dictionary)
- gui.impl.pub.dialog_window.CachedBlur - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.CachedBlur.enabled (Runtime property descriptor)
- gui.impl.pub.dialog_window.CachedBlur - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.CachedBlur.fini (Runtime class dictionary)
- gui.impl.pub.dialog_window.CachedBlur - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.CachedBlur.disable (Runtime class dictionary)
- gui.impl.pub.dialog_window.CachedBlur - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.CachedBlur.changeRect (Runtime class dictionary)
- gui.impl.pub.dialog_window.CachedBlur - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.CachedBlur.config (Runtime property descriptor)
- gui.impl.pub.dialog_window - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.pub.dialog_window.AsyncScope - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.dialog_window.AsyncScope - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.AsyncScope.destroy (Runtime class dictionary)
- gui.impl.pub.dialog_window.AsyncScope - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.AsyncScope.registerObject (Runtime class dictionary)
- gui.impl.pub.dialog_window.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.dialog_window.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.pub.dialog_window.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.pub.dialog_window.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.pub.dialog_window.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.pub.dialog_window.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.pub.dialog_window.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindow._setIconHighlight (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindow._finalize (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindow._setAnimationHighlight (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindow._setBackgroundImage (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindow._onFocus (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindow._setButtonEnabled (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.DialogWindow.viewModel (Runtime property descriptor)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindow._getResultData (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindow._addButton (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.DialogWindow.contentViewModel (Runtime property descriptor)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindow.wait (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.DialogWindow.bottomContentViewModel (Runtime property descriptor)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindow._onClosed (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindow._setShowSoundId (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindow._removeAllButtons (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindow._onButtonClick (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindow._initialize (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindow._setPreset (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogWindow._getButton (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.setLabel (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.setDoSetFocus (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.getIconAfterText (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.setIsEnabled (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.getLabel (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.getName (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.getTooltipHeader (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.setTooltipHeader (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.setRawLabel (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.setName (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.getIcon (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel._initialize (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.getIsEnabled (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.setTooltipBody (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.getRawLabel (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.setSoundDown (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.getSoundDown (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.setIconAfterText (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.getTooltipBody (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.setIcon (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogButtonModel.getDoSetFocus (Runtime class dictionary)
- gui.impl.pub.dialog_window.SingleDialogResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.pub.dialog_window.SingleDialogResult - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.SingleDialogResult.busy (Runtime property descriptor)
- gui.impl.pub.dialog_window.SingleDialogResult - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.SingleDialogResult._make (Runtime class dictionary)
- gui.impl.pub.dialog_window.SingleDialogResult - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.SingleDialogResult._replace (Runtime class dictionary)
- gui.impl.pub.dialog_window.SingleDialogResult - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.SingleDialogResult._asdict (Runtime class dictionary)
- gui.impl.pub.dialog_window.SingleDialogResult - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.SingleDialogResult.result (Runtime property descriptor)
- gui.impl.pub.dialog_window.DialogFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.dialog_window.Window - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window.load (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._cFocusChanged (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.Window.layer (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._cInit (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.Window.uniqueID (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._Window__attachToDecorator (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window.show (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window.tryFocus (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.Window.typeFlag (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._cFini (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._onReady (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._swapShowingStates (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._getDecoratorViewModel (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.Window.showingStatus (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._cPositionChanged (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window.setParent (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window.resetLayer (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._onContentReady (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._cReady (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._onHidden (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.Window.windowFlags (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._Window__detachFromDecorator (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.Window.content (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._Window__detachFromContent (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.Window.isReady (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._onShown (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window.destroy (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.Window.size (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window.isHidden (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._onContentReleased (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._Window__onContentStatusChanged (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._cResized (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._finalize (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._onDecoratorReady (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.Window.parent (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._onFocus (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._Window__attachToContent (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._onDecoratorReleased (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window.hide (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window.canBeClosed (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window.checkWindowFlags (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.Window.decorator (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window.setContent (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._cWindowStatusChanged (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.Window.globalPosition (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window.setDecorator (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window.isModal (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._initialize (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window.setLayer (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window.reload (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.Window.isFocused (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.Window.stateFlag (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.Window.modalityFlag (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.Window.position (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window.getName (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.Window.windowStatus (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.Window._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.pub.dialog_window.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.impl.pub.dialog_window.DialogViewMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.dialog_window.DialogViewMixin - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogViewMixin._getAdditionalData (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogViewMixin - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogViewMixin._sendDialogResult (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogViewMixin - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogViewMixin._dispose (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogViewMixin - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.DialogViewMixin.wait (Runtime class dictionary)
- gui.impl.pub.dialog_window - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.pub.dialog_window.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.dialog_window.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.dialog_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.pub.dialog_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.pub.dialog_window.ViewSettings - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.ViewSettings.clear (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.ViewSettings.flags (Runtime property descriptor)
- gui.impl.pub.dialog_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.pub.dialog_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.dialog_window.ViewSettings.model (Runtime property descriptor)
- gui.impl.pub.dialog_window.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.dialog_window.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.pub.dialog_window.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.dialog_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.dialog_window.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)