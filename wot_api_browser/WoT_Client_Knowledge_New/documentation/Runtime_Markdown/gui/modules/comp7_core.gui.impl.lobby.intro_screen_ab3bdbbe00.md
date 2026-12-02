# comp7_core.gui.impl.lobby.intro_screen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_core.gui.impl.lobby.intro_screen
- **Objects:** 74
- **Updated:** 2026-12-02 10:58:34

## Objects

### comp7_core.gui.impl.lobby.intro_screen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "IGlobalListener", 
    "ISettingsCore", 
    "IntroScreen", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "comp7_core_model_helpers", 
    "createTooltipData", 
    "dependency", 
    "event_dispatcher", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_core.gui.impl.lobby.intro_screen.BackportTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### comp7_core.gui.impl.lobby.intro_screen.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_core.gui.impl.lobby.intro_screen.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.gui.impl.lobby.intro_screen.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.gui.impl.lobby.intro_screen.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_core.gui.impl.lobby.intro_screen.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore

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

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_IntroScreen__addListeners", 
    "_IntroScreen__onClose", 
    "_IntroScreen__onPollServerTime", 
    "_IntroScreen__onStatusUpdated", 
    "_IntroScreen__removeListeners", 
    "_IntroScreen__settingsCore", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_finalize", 
    "_modeController", 
    "_modelClazz", 
    "_onLoading", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_updateData", 
    "_yearStateClazz", 
    "createToolTip", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__onPollServerTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__onStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._calendarDayTooltipID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._modelClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._seasonNameClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._seasonStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._yearStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

### comp7_core.gui.impl.lobby.intro_screen.R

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

### comp7_core.gui.impl.lobby.intro_screen.ViewFlags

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

### comp7_core.gui.impl.lobby.intro_screen.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewFlags"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl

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

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewSettings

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

### comp7_core.gui.impl.lobby.intro_screen.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.intro_screen._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### comp7_core.gui.impl.lobby.intro_screen.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- comp7_core.gui.impl.lobby.intro_screen.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.ViewFlags - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ViewFlags.getViewType (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ViewImpl._finalize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createPopOver (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ViewImpl._onLoading (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createToolTip (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7_core.gui.impl.lobby.intro_screen - **IMPORTS** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers (Runtime module namespace reference)
- comp7_core.gui.impl.lobby.intro_screen - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.IGlobalListener.startGlobalListening (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7_core.gui.impl.lobby.intro_screen - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__onStatusUpdated (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen.onPrbEntitySwitched (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen._finalize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen._seasonNameClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen.viewModel (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__onPollServerTime (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__removeListeners (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen._seasonStateClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen._modelClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen._onLoading (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen.createToolTip (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen._modeController (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__onClose (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen._updateData (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen._yearStateClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__addListeners (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_core.gui.impl.lobby.intro_screen.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.ViewSettings - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.intro_screen.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ViewSettings - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.intro_screen.ViewSettings.layoutID (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ViewSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ViewSettings.clear (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewSettings - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.intro_screen.ViewSettings.flags (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ViewSettings - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.intro_screen.ViewSettings.proxy (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ViewSettings - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.intro_screen.ViewSettings.model (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.clearStorages (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.isReady (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.revertSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.applySetting (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.fini (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.applyStorages (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.interfaceScale (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.packSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.isSettingChanged (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.clear (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.serverSettings (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.init (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.previewSetting (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.getSetting (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.getApplyMethod (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.storages (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.options (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.applySettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.confirmChanges (Runtime class dictionary)