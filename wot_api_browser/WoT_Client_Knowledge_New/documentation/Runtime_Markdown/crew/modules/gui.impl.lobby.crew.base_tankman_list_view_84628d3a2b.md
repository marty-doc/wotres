# gui.impl.lobby.crew.base_tankman_list_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.base_tankman_list_view
- **Objects:** 52
- **Updated:** 2026-12-02 11:11:15

## Objects

### gui.impl.lobby.crew.base_tankman_list_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/base_tankman_list_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BaseCrewSoundView", 
    "BaseTankmanListView", 
    "DismissedToggleTooltip", 
    "IAppLoader", 
    "NO_SLOT", 
    "NO_VEHICLE_ID", 
    "R", 
    "TooltipConstants", 
    "_START_CARDS_LIMIT", 
    "args2params", 
    "createBackportTooltipContent", 
    "dependency", 
    "dialogs", 
    "playRecruitVoiceover", 
    "recruit_helper", 
    "restore_contoller"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseCrewSoundView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Sound and Audio, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillRecruitCard", 
    "_fillRecruits", 
    "_fillTankmanCard", 
    "_fillTankmen", 
    "_fillVisibleCards", 
    "_filterState", 
    "_finalize", 
    "_getEvents", 
    "_onLoadCards", 
    "_onPlayVoiceover", 
    "_onTankmanRestore", 
    "_onTankmenBufferUpdated", 
    "_recruitsProvider", 
    "_tankmenProvider", 
    "appLoader", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillRecruitCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, recruitInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillRecruits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, limit, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillTankmanCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, limit, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillVisibleCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._filterState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._onLoadCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._onPlayVoiceover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, recruitID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

**Additional Topics:** User Interface, Sound and Audio, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._onTankmanRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._onTankmenBufferUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._recruitsProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._tankmenProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip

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
    "_fillModel", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader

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

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, BigWorld Engine, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.NO_SLOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.NO_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles, Equipment and Consumables

### gui.impl.lobby.crew.base_tankman_list_view.R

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

### gui.impl.lobby.crew.base_tankman_list_view.TooltipConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "COMMANDER_BONUS", 
    "CREW_SKILL_UNTRAINED", 
    "DIRECTIVE", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_FULLY_TRAINED", 
    "SKILL", 
    "SKILLS_EFFICIENCY", 
    "SKILL_ALT", 
    "SKIN", 
    "TANKMAN", 
    "TANKMAN_NOT_RECRUITED", 
    "UNIQUE_VOICEOVER_WITCHES", 
    "VEHICLE_CREW_MEMBER_IN_HANGAR", 
    "VEHICLE_PREVIEW_CREW_MEMBER", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.TooltipConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.TooltipConstants"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view._START_CARDS_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.createBackportTooltipContent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (specialAlias=, specialArgs=, isSpecial=True, tooltip=, tooltipData=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_tankman_list_view.playRecruitVoiceover

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (voiceoverParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Sound and Audio, Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView (Runtime class __bases__)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillRecruits (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._onLoadCards (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillVisibleCards (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._tankmenProvider (Runtime property descriptor)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillRecruitCard (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._onPlayVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._onTankmenBufferUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillTankmanCard (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._recruitsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._onTankmanRestore (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._filterState (Runtime property descriptor)
- gui.impl.lobby.crew.base_tankman_list_view - **IMPORTS** -> gui.server_events.recruit_helper (Runtime module namespace reference)
- gui.impl.lobby.crew.base_tankman_list_view - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.base_tankman_list_view.BaseCrewSoundView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.base_tankman_list_view - **IMPORTS** -> gui.game_control.restore_contoller (Runtime module namespace reference)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.base_tankman_list_view.TooltipConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.base_tankman_list_view.TooltipConstants - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_tankman_list_view.TooltipConstants._initialize (Runtime class dictionary)