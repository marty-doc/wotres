# comp7.gui.impl.lobby.tournaments.ols_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/comp7.gui.impl.lobby.tournaments.ols_view
- **Objects:** 29
- **Updated:** 2026-12-02 10:58:24

## Objects

### comp7.gui.impl.lobby.tournaments.ols_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/tournaments/ols_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IngameTournamentType", 
    "MatchStage", 
    "OlsView", 
    "R", 
    "TournamentView", 
    "absolute_import", 
    "event_dispatcher"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.IngameTournamentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "OLS", 
    "WCI", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.IngameTournamentType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.IngameTournamentType"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.MatchStage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "GRANDFINALS", 
    "LBFINALS", 
    "LBROUND1", 
    "LBROUND2", 
    "LBSEMIFINALS", 
    "ROUNDROBIN", 
    "UBFINALS", 
    "UBSEMIFINALS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.MatchStage._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.MatchStage"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.OlsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_MATCH_ROUND_TO_MATCH_STAGE", 
    "_TOURNAMENT_TYPE", 
    "_TOURNAMENT_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onGoToTokenStore"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.OlsView._onGoToTokenStore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.OlsView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.tournaments.ols_view.R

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

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_INGAME_TOURNAMENT_MATCH_STATE_TO_UI_STATE", 
    "_MATCH_ROUND_TO_MATCH_STAGE", 
    "_TIMER_UPDATE_RANDOM_DELTA", 
    "_TOURNAMENT_TYPE", 
    "_TOURNAMENT_VIEW", 
    "_TournamentView__BRACKET_TYPE_TO_MATCH_STAGE", 
    "_TournamentView__externalLinksCtrl", 
    "_TournamentView__fillMatchData", 
    "_TournamentView__fillModelData", 
    "_TournamentView__fillStreamingTypes", 
    "_TournamentView__fillTeamData", 
    "_TournamentView__getOverviewState", 
    "_TournamentView__onClose", 
    "_TournamentView__onGoToShop", 
    "_TournamentView__onRefresh", 
    "_TournamentView__onTournamentWGCGDataUpdated", 
    "_TournamentView__onWatchStreamOne", 
    "_TournamentView__onWatchStreamTwo", 
    "_TournamentView__pollServerTime", 
    "_TournamentView__setUpdateCallback", 
    "_TournamentView__tournamentController", 
    "_TournamentView__updateTournamentData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getMatchStage", 
    "_onGoToTokenStore", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillMatchData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matchModel, matchData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillStreamingTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillTeamData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__getOverviewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onGoToShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onTournamentWGCGDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onWatchStreamOne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onWatchStreamTwo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__pollServerTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__setUpdateCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__updateTournamentData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._getMatchStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matchData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._onGoToTokenStore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.ols_view.TournamentView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.ols_view.TournamentView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- comp7.gui.impl.lobby.tournaments.ols_view.IngameTournamentType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.ols_view.IngameTournamentType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.IngameTournamentType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.MatchStage - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.ols_view.MatchStage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.MatchStage._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.OlsView - **INHERITS** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.ols_view.OlsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.OlsView._onGoToTokenStore (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view - **IMPORTS** -> comp7.gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__setUpdateCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onTournamentWGCGDataUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onRefresh (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillStreamingTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._getMatchStage (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._onGoToTokenStore (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillTeamData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__pollServerTime (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillMatchData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onGoToShop (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__fillModelData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__updateTournamentData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onWatchStreamTwo (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__getOverviewState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.ols_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.ols_view.TournamentView._TournamentView__onWatchStreamOne (Runtime class dictionary)