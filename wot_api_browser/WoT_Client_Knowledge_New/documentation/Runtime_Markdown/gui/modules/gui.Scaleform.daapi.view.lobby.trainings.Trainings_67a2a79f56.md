# gui.Scaleform.daapi.view.lobby.trainings.Trainings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.trainings.Trainings
- **Objects:** 45
- **Updated:** 2026-12-02 11:02:18

## Objects

### gui.Scaleform.daapi.view.lobby.trainings.Trainings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/trainings/Trainings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BATTLE_TYPES", 
    "ChannelCarouselEvent", 
    "EVENT_BUS_SCOPE", 
    "JoinTrainingCtx", 
    "MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES", 
    "POP_UP_CRITERIA", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_TYPE", 
    "R", 
    "SFViewLoadParams", 
    "SPECIAL_CLIENT_WINDOWS", 
    "TrainingSettingsCtx", 
    "Trainings", 
    "TrainingsListBase", 
    "WindowLayer", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "channel_num_gen", 
    "events", 
    "g_eventBus", 
    "g_eventDispatcher"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ASSAULT", 
    "ASSAULT1", 
    "ASSAULT2", 
    "CLAN", 
    "COMP7", 
    "CTF", 
    "CTF_30X30", 
    "DOMINATION", 
    "DOMINATION_30X30", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_TRAINING", 
    "ESCORT", 
    "EVENT", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FORTIFICATION", 
    "HISTORICAL", 
    "NATION", 
    "NEUTRAL", 
    "RANDOM", 
    "RANKED", 
    "RANKED_10X10", 
    "RESOURCE_POINT", 
    "SQUAD", 
    "TEAM", 
    "TEAM_7X7", 
    "TRAINING", 
    "platoon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.ChannelCarouselEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CLOSE_ALL_EXCEPT_CURRENT", 
    "CLOSE_BUTTON_CLICK", 
    "MINIMIZE_ALL_CHANNELS", 
    "ON_WINDOW_CHANGE_FOCUS", 
    "ON_WINDOW_CHANGE_OPEN_STATE", 
    "OPEN_BUTTON_CLICK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.JoinTrainingCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANNEL_CAROUSEL_ITEM_TYPE_MESSENGER", 
    "CHANNEL_CAROUSEL_ITEM_TYPE_PREBATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.PREBATTLE_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.R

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

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.SPECIAL_CLIENT_WINDOWS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "EPIC_TRAINING_LIST", 
    "EPIC_TRAINING_ROOM", 
    "TRAINING_LIST", 
    "TRAINING_ROOM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_TrainingSettingsCtx__arenaTypeID", 
    "_TrainingSettingsCtx__isDevBattle", 
    "_TrainingSettingsCtx__roundLen", 
    "areSettingsChanged", 
    "fetch", 
    "getArenaTypeID", 
    "getRoundLen", 
    "isArenaTypeIDChanged", 
    "isDevBattle", 
    "isRoundLenChanged", 
    "setArenaTypeID", 
    "setRoundLen"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.areSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.fetch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.getArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.getRoundLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.isArenaTypeIDChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.isDevBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.isRoundLenChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.setArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.setRoundLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roundLen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Trainings__updateWindowOpenState", 
    "_dispose", 
    "_getViewData", 
    "_populate", 
    "createTrainingRequest", 
    "joinTrainingRequest"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings._Trainings__updateWindowOpenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings._getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings.createTrainingRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings.joinTrainingRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_TrainingsListBase__doLeave", 
    "_TrainingsListBase__setViewData", 
    "_createTrainingRoom", 
    "_dispose", 
    "_getViewData", 
    "_lobbyContext", 
    "_populate", 
    "onEscape", 
    "onLeave", 
    "onLegacyListReceived", 
    "onWindowMinimize", 
    "sendData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.TrainingFormMeta.TrainingFormMeta", 
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase._TrainingsListBase__doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase._TrainingsListBase__setViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase._createTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase._getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase.onEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase.onLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase.onLegacyListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase.onWindowMinimize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase.sendData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listData, playersTotal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.WindowLayer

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

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.Trainings.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.trainings.Trainings - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase - **INHERITS** -> gui.Scaleform.daapi.view.meta.TrainingFormMeta.TrainingFormMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase.onLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase.onEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase.sendData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase.onLegacyListReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase._TrainingsListBase__doLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase._getViewData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase._createTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase._TrainingsListBase__setViewData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingsListBase.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.areSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.isArenaTypeIDChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.setArenaTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.isDevBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.isRoundLenChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.getRoundLen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.getArenaTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.fetch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.TrainingSettingsCtx.setRoundLen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings - **IMPORTS** -> messenger.ext.channel_num_gen (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.JoinTrainingCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings - **INHERITS** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings.createTrainingRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings.joinTrainingRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings._Trainings__updateWindowOpenState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.Trainings._getViewData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.SPECIAL_CLIENT_WINDOWS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.ChannelCarouselEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.BATTLE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.Trainings.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)