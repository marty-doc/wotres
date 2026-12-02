# gui.impl.lobby.mapbox.map_box_awards_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.mapbox.map_box_awards_view
- **Objects:** 46
- **Updated:** 2026-12-02 11:12:30

## Objects

### gui.impl.lobby.mapbox.map_box_awards_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/mapbox/map_box_awards_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "LobbyNotificationWindow", 
    "MapBoxAwardsView", 
    "MapBoxAwardsViewModel", 
    "MapBoxAwardsViewWindow", 
    "MapBoxSounds", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "getMapboxBonusPacker", 
    "getMapboxRewardTooltip", 
    "getMapboxViewSoundSpace", 
    "packMapboxRewardModelAndTooltip", 
    "playSound"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LobbyNotificationWindow__appLoader", 
    "_LobbyNotificationWindow__initialParent", 
    "_getParent", 
    "load"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow._getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow"
}

### gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow"
}

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MapBoxAwardsView__numBattles", 
    "_MapBoxAwardsView__reward", 
    "_MapBoxAwardsView__tooltips", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getBattlesNumber", 
    "getRewardsType", 
    "rewards", 
    "setBattlesNumber"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel.getBattlesNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel.rewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel.setBattlesNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "REWARD_SCREEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxSounds._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.MapBoxSounds"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.R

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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl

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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl"
}

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl"
}

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings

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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.map_box_awards_view.WindowFlags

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

### gui.impl.lobby.mapbox.map_box_awards_view.getMapboxBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.getMapboxRewardTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, tooltipData, parentWindow)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.map_box_awards_view.getMapboxViewSoundSpace

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enterEvent=, exitEvent=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.impl.lobby.mapbox.map_box_awards_view.packMapboxRewardModelAndTooltip

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.map_box_awards_view.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

## Relationships

- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow.load (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow._getParent (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel.setBattlesNumber (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel.rewards (Runtime property descriptor)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel.getBattlesNumber (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxSounds - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxSounds - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.map_box_awards_view.MapBoxSounds._member_type_ (Runtime class dictionary)