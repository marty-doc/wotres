# gui.impl.lobby.common.info_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.common.info_view
- **Objects:** 138
- **Updated:** 2026-12-02 11:11:08

## Objects

### gui.impl.lobby.common.info_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/common/info_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AsyncReturn", 
    "ContentData", 
    "DEFAULT_CONTENT_DATA", 
    "IInfoWindowProcessor", 
    "ISettingsCore", 
    "InfoView", 
    "InfoViewModel", 
    "LobbyWindow", 
    "ViewImpl", 
    "ViewSettings", 
    "Window", 
    "WindowFlags", 
    "_InfoWindow", 
    "_InfoWindowProcessor", 
    "_logger", 
    "createContentData", 
    "dependency", 
    "g_playerEvents", 
    "getInfoWindowProc", 
    "logging", 
    "partial", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.AsyncReturn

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.common.info_view.ContentData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "createContent"
  ], 
  "bases": [
    "gui.impl.lobby.common.info_view._ContentData"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.ContentData.createContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ContentData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.DEFAULT_CONTENT_DATA

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.impl.lobby.common.info_view.ContentData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.IInfoWindowProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "setShown", 
    "show", 
    "showAllowed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.common.info_view.IInfoWindowProcessor.setShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.IInfoWindowProcessor"
}

### gui.impl.lobby.common.info_view.IInfoWindowProcessor.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.IInfoWindowProcessor"
}

### gui.impl.lobby.common.info_view.IInfoWindowProcessor.showAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.IInfoWindowProcessor"
}

### gui.impl.lobby.common.info_view.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.InfoView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_InfoView__onClose", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.InfoView._InfoView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.InfoView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.InfoView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.InfoView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.InfoView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.InfoView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.InfoView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.InfoView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.common.info_view.InfoViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "onClose"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.common.info_view.InfoViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.InfoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.common.info_view.LobbyWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LobbyWindow__appLoader", 
    "_LobbyWindow__gui", 
    "_LobbyWindow__loadedWindowPredicate", 
    "_getParent", 
    "getInstances"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.common.info_view.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.LobbyWindow"
}

### gui.impl.lobby.common.info_view.LobbyWindow._getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.LobbyWindow"
}

### gui.impl.lobby.common.info_view.LobbyWindow.getInstances

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.LobbyWindow"
}

### gui.impl.lobby.common.info_view.ViewImpl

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ViewImpl"
}

### gui.impl.lobby.common.info_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ViewImpl"
}

### gui.impl.lobby.common.info_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.info_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.info_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.info_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.info_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.info_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.info_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.info_view.Window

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

### gui.impl.lobby.common.info_view.Window._Window__attachToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._Window__attachToDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._Window__detachFromContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._Window__detachFromDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._Window__onContentStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._Window__onDecoratorStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._cPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._cResized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._cWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._getDecoratorViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._onContentReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.checkWindowFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.globalPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.isModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.modalityFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.resetLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.setDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, decorator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.setLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.setParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.size

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.stateFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.tryFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.typeFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.windowFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.Window.windowStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.info_view.Window"
}

### gui.impl.lobby.common.info_view.WindowFlags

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

### gui.impl.lobby.common.info_view._InfoWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_InfoWindow__closeCallback", 
    "_InfoWindow__onDisconnected", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.lobby.common.info_view._InfoWindow._InfoWindow__onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view._InfoWindow"
}

### gui.impl.lobby.common.info_view._InfoWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view._InfoWindow"
}

### gui.impl.lobby.common.info_view._InfoWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view._InfoWindow"
}

### gui.impl.lobby.common.info_view._InfoWindowProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_InfoWindowProcessor__loadWindow", 
    "_InfoWindowProcessor__settingsCore", 
    "contentData", 
    "layoutID", 
    "setShown", 
    "show", 
    "showAllowed", 
    "uiStorageKey", 
    "wndFlags"
  ], 
  "bases": [
    "gui.impl.lobby.common.info_view.IInfoWindowProcessor"
  ]
}

### gui.impl.lobby.common.info_view._InfoWindowProcessor._InfoWindowProcessor__loadWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view._InfoWindowProcessor"
}

### gui.impl.lobby.common.info_view._InfoWindowProcessor.setShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view._InfoWindowProcessor"
}

### gui.impl.lobby.common.info_view._InfoWindowProcessor.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view._InfoWindowProcessor"
}

### gui.impl.lobby.common.info_view._InfoWindowProcessor.showAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.info_view._InfoWindowProcessor"
}

### gui.impl.lobby.common.info_view._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.common.info_view.createContentData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.info_view.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.common.info_view.getInfoWindowProc

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.common.info_view.partial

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

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.lobby.common.info_view.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.info_view.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.common.info_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.common.info_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.common.info_view.InfoView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.common.info_view.InfoView - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.InfoView.viewModel (Runtime property descriptor)
- gui.impl.lobby.common.info_view.InfoView - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.InfoView._finalize (Runtime class dictionary)
- gui.impl.lobby.common.info_view.InfoView - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.InfoView._InfoView__onClose (Runtime class dictionary)
- gui.impl.lobby.common.info_view.InfoView - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.InfoView._initialize (Runtime class dictionary)
- gui.impl.lobby.common.info_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.common.info_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.common.info_view.Window - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window.load (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._cFocusChanged (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.Window.layer (Runtime property descriptor)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._cInit (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.Window.uniqueID (Runtime property descriptor)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._Window__attachToDecorator (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window.show (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window.tryFocus (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.Window.typeFlag (Runtime property descriptor)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._cFini (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._onReady (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._getDecoratorViewModel (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.Window.showingStatus (Runtime property descriptor)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._cPositionChanged (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window.setParent (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window.resetLayer (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._onContentReady (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._cReady (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._onHidden (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.Window.windowFlags (Runtime property descriptor)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._Window__detachFromDecorator (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.Window.content (Runtime property descriptor)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._Window__detachFromContent (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.Window.isReady (Runtime property descriptor)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._onShown (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window.destroy (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.Window.size (Runtime property descriptor)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window.isHidden (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._onContentReleased (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._Window__onContentStatusChanged (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._cResized (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._finalize (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.Window.parent (Runtime property descriptor)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._onFocus (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._Window__attachToContent (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window.hide (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window.canBeClosed (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window.checkWindowFlags (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.Window.decorator (Runtime property descriptor)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window.setContent (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._cWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.Window.globalPosition (Runtime property descriptor)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window.setDecorator (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window.isModal (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._initialize (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window.setLayer (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window.reload (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.Window.isFocused (Runtime property descriptor)
- gui.impl.lobby.common.info_view.Window - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.Window.stateFlag (Runtime property descriptor)
- gui.impl.lobby.common.info_view.Window - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.Window.modalityFlag (Runtime property descriptor)
- gui.impl.lobby.common.info_view.Window - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.Window.position (Runtime property descriptor)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window.getName (Runtime class dictionary)
- gui.impl.lobby.common.info_view.Window - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.Window.windowStatus (Runtime property descriptor)
- gui.impl.lobby.common.info_view.Window - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.Window._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.lobby.common.info_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.impl.lobby.common.info_view.ContentData (Instance found in module global namespace)
- gui.impl.lobby.common.info_view._InfoWindowProcessor - **INHERITS** -> gui.impl.lobby.common.info_view.IInfoWindowProcessor (Runtime class __bases__)
- gui.impl.lobby.common.info_view._InfoWindowProcessor - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view._InfoWindowProcessor._InfoWindowProcessor__loadWindow (Runtime class dictionary)
- gui.impl.lobby.common.info_view._InfoWindowProcessor - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view._InfoWindowProcessor.show (Runtime class dictionary)
- gui.impl.lobby.common.info_view._InfoWindowProcessor - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view._InfoWindowProcessor.showAllowed (Runtime class dictionary)
- gui.impl.lobby.common.info_view._InfoWindowProcessor - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view._InfoWindowProcessor.setShown (Runtime class dictionary)
- gui.impl.lobby.common.info_view._InfoWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.lobby.common.info_view._InfoWindow - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view._InfoWindow._InfoWindow__onDisconnected (Runtime class dictionary)
- gui.impl.lobby.common.info_view._InfoWindow - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view._InfoWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.common.info_view._InfoWindow - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view._InfoWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.common.info_view.LobbyWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.common.info_view.LobbyWindow - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.LobbyWindow._getParent (Runtime class dictionary)
- gui.impl.lobby.common.info_view.LobbyWindow - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- gui.impl.lobby.common.info_view.LobbyWindow - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.LobbyWindow.getInstances (Runtime class dictionary)
- gui.impl.lobby.common.info_view.InfoViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.info_view.InfoViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.InfoViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.info_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.common.info_view.ContentData - **INHERITS** -> gui.impl.lobby.common.info_view._ContentData (Runtime class __bases__)
- gui.impl.lobby.common.info_view.ContentData - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ContentData.createContent (Runtime class dictionary)
- gui.impl.lobby.common.info_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.common.info_view - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.impl.lobby.common.info_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.common.info_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.common.info_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.common.info_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.common.info_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.common.info_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.common.info_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.common.info_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.common.info_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.common.info_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.common.info_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.common.info_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.common.info_view.IInfoWindowProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.info_view.IInfoWindowProcessor - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.IInfoWindowProcessor.show (Runtime class dictionary)
- gui.impl.lobby.common.info_view.IInfoWindowProcessor - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.IInfoWindowProcessor.showAllowed (Runtime class dictionary)
- gui.impl.lobby.common.info_view.IInfoWindowProcessor - **DECLARES_METHOD** -> gui.impl.lobby.common.info_view.IInfoWindowProcessor.setShown (Runtime class dictionary)